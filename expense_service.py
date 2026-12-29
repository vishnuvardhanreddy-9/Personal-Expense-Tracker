
import re
from decimal import Decimal
from datetime import date
from contextlib import closing
from database import get_connection


CATEGORIES = [
    "Food",
    "Travel",
    "Shopping",
    "Bills",
    "Entertainment",
    "Others"
]


def amount_to_paise(amount, allow_zero=False):
    value = str(amount).strip()

    if not re.fullmatch(r"[0-9]+(\.[0-9]{1,2})?|\.[0-9]{1,2}", value):
        raise ValueError("Enter a valid amount with up to two decimal places.")

    amount = Decimal(value)

    if amount == 0 and not allow_zero:
        raise ValueError("Amount must be greater than zero.")

    if amount > 10000000:
        raise ValueError("Amount cannot exceed ₹1 crore.")

    return int(amount * 100)


def validate_date(value):
    try:
        parsed_date = date.fromisoformat(value)

        if parsed_date.isoformat() != value:
            raise ValueError()

    except (ValueError, TypeError):
        raise ValueError("Please enter a valid date.")

    return value


def validate_expense(title, amount, category, expense_date):
    title = title.strip()

    if not title:
        raise ValueError("Expense title cannot be empty.")

    amount_paise = amount_to_paise(amount)

    if category not in CATEGORIES:
        raise ValueError("Please select a valid category.")

    validate_date(expense_date)

    return title, amount_paise


def add_expense(user_id, title, amount, category,
                expense_date, description=""):

    title, amount_paise = validate_expense(
        title, amount, category, expense_date
    )

    with closing(get_connection()) as conn:
        cursor = conn.execute("""
            INSERT INTO expenses
            (user_id, title, amount_paise, category,
             expense_date, description)
            VALUES (?, ?, ?, ?, ?, ?)
        """, (
            user_id,
            title,
            amount_paise,
            category,
            expense_date,
            description.strip()
        ))

        conn.commit()
        return cursor.lastrowid


def get_expenses(user_id, search="", category="",
                 start_date="", end_date=""):

    query = "SELECT * FROM expenses WHERE user_id = ?"
    params = [user_id]

    if search.strip():
        query += " AND instr(lower(title), lower(?)) > 0"
        params.append(search.strip())

    if category:
        if category not in CATEGORIES:
            raise ValueError("Please select a valid category.")

        query += " AND category = ?"
        params.append(category)

    if start_date:
        validate_date(start_date)
        query += " AND expense_date >= ?"
        params.append(start_date)

    if end_date:
        validate_date(end_date)
        query += " AND expense_date <= ?"
        params.append(end_date)

    if start_date and end_date and start_date > end_date:
        raise ValueError("Start date cannot be after end date.")

    query += " ORDER BY expense_date DESC, id DESC"

    with closing(get_connection()) as conn:
        expenses = conn.execute(query, params).fetchall()

        return [dict(expense) for expense in expenses]


def get_expense(user_id, expense_id):
    with closing(get_connection()) as conn:
        expense = conn.execute("""
            SELECT * FROM expenses
            WHERE id = ? AND user_id = ?
        """, (expense_id, user_id)).fetchone()

        if expense is None:
            raise ValueError("Expense not found.")

        return dict(expense)


def update_expense(user_id, expense_id, title, amount,
                   category, expense_date, description=""):

    title, amount_paise = validate_expense(
        title, amount, category, expense_date
    )

    with closing(get_connection()) as conn:
        cursor = conn.execute("""
            UPDATE expenses
            SET title = ?,
                amount_paise = ?,
                category = ?,
                expense_date = ?,
                description = ?
            WHERE id = ? AND user_id = ?
        """, (
            title,
            amount_paise,
            category,
            expense_date,
            description.strip(),
            expense_id,
            user_id
        ))

        if cursor.rowcount == 0:
            raise ValueError("Expense not found.")

        conn.commit()


def delete_expense(user_id, expense_id):
    with closing(get_connection()) as conn:
        cursor = conn.execute("""
            DELETE FROM expenses
            WHERE id = ? AND user_id = ?
        """, (expense_id, user_id))

        if cursor.rowcount == 0:
            raise ValueError("Expense not found.")

        conn.commit()


def get_summary(user_id):
    expenses = get_expenses(user_id)

    category_totals = {
        category: 0 for category in CATEGORIES
    }

    total_paise = 0

    for expense in expenses:
        amount = expense["amount_paise"]
        category = expense["category"]

        total_paise += amount
        category_totals[category] += amount

    highest_category = "N/A"

    if expenses:
        highest_amount = max(category_totals.values())

        highest_category = ", ".join(
            category for category, amount in category_totals.items()
            if amount == highest_amount
        )

    return {
        "total_paise": total_paise,
        "expense_count": len(expenses),
        "category_totals": category_totals,
        "highest_category": highest_category
    }


def validate_month(month):
    try:
        validate_date(month + "-01")
    except (ValueError, TypeError):
        raise ValueError("Please enter a valid month.")


def set_monthly_budget(user_id, month, amount):
    validate_month(month)

    budget_paise = amount_to_paise(amount, allow_zero=True)

    with closing(get_connection()) as conn:
        conn.execute("""
            INSERT INTO monthly_budgets
            (user_id, month, budget_paise)
            VALUES (?, ?, ?)
            ON CONFLICT(user_id, month)
            DO UPDATE SET budget_paise = excluded.budget_paise
        """, (user_id, month, budget_paise))

        conn.commit()


def get_monthly_budget(user_id, month=None):
    if month is None:
        month = date.today().strftime("%Y-%m")

    validate_month(month)

    with closing(get_connection()) as conn:
        budget = conn.execute("""
            SELECT budget_paise
            FROM monthly_budgets
            WHERE user_id = ? AND month = ?
        """, (user_id, month)).fetchone()

        spent = conn.execute("""
            SELECT COALESCE(SUM(amount_paise), 0) AS total
            FROM expenses
            WHERE user_id = ?
            AND substr(expense_date, 1, 7) = ?
        """, (user_id, month)).fetchone()["total"]

    budget_paise = budget["budget_paise"] if budget else None
    remaining = None
    is_exceeded = False

    if budget_paise is not None:
        remaining = budget_paise - spent
        is_exceeded = spent > budget_paise

    return {
        "month": month,
        "budget_paise": budget_paise,
        "spent_paise": spent,
        "remaining_paise": remaining,
        "is_exceeded": is_exceeded
    }
