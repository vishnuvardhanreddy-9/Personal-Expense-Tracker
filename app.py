
import os
import secrets
import sqlite3

from datetime import date
from decimal import Decimal
from flask import Flask, render_template, request, redirect, url_for, flash
from database import init_db

from expense_service import (
    CATEGORIES,
    add_expense,
    get_expenses,
    get_expense,
    update_expense,
    delete_expense,
    get_summary,
    set_monthly_budget,
    get_monthly_budget,
    validate_month
)


app = Flask(__name__)
app.secret_key = os.environ.get("SECRET_KEY") or secrets.token_hex(32)

init_db()


@app.template_filter("money")
def format_money(paise):
    if paise is None:
        return "Not set"

    amount = Decimal(abs(paise)) / 100
    sign = "-" if paise < 0 else ""

    return f"{sign}₹{amount:,.2f}"


def expense_form_data():
    return {
        "title": request.form.get("title", ""),
        "amount": request.form.get("amount", ""),
        "category": request.form.get("category", ""),
        "expense_date": request.form.get("expense_date", ""),
        "description": request.form.get("description", "")
    }


def dashboard_redirect(edit_id=None):
    month = request.form.get("month", "")

    try:
        validate_month(month)
    except ValueError:
        month = date.today().strftime("%Y-%m")

    return redirect(url_for("index", month=month, edit=edit_id))


@app.route("/")
def index():
    search = request.args.get("search", "")
    category = request.args.get("category", "")
    start_date = request.args.get("start_date", "")
    end_date = request.args.get("end_date", "")

    month = request.args.get(
        "month", date.today().strftime("%Y-%m")
    )

    edit_id = request.args.get("edit", type=int)
    editing_expense = None

    try:
        expenses = get_expenses(
            search, category, start_date, end_date
        )
    except ValueError as error:
        flash(str(error), "error")
        expenses = get_expenses()

        search = ""
        category = ""
        start_date = ""
        end_date = ""

    try:
        budget = get_monthly_budget(month)
    except ValueError as error:
        flash(str(error), "error")

        month = date.today().strftime("%Y-%m")
        budget = get_monthly_budget(month)

    if edit_id is not None:
        try:
            editing_expense = get_expense(edit_id)
        except ValueError as error:
            flash(str(error), "error")

    return render_template(
        "index.html",
        expenses=expenses,
        summary=get_summary(),
        budget=budget,
        categories=CATEGORIES,
        editing_expense=editing_expense,
        search=search,
        selected_category=category,
        start_date=start_date,
        end_date=end_date,
        selected_month=month,
        today=date.today().isoformat()
    )


@app.route("/expenses/add", methods=["POST"])
def create_expense():
    try:
        add_expense(**expense_form_data())
        flash("Expense added successfully.", "success")

    except ValueError as error:
        flash(str(error), "error")

    except sqlite3.Error:
        app.logger.exception("Unable to add expense")
        flash("Unable to save expense. Please try again.", "error")

    return dashboard_redirect()


@app.route("/expenses/edit/<int:expense_id>", methods=["POST"])
def edit_expense(expense_id):
    try:
        update_expense(expense_id, **expense_form_data())
        flash("Expense updated successfully.", "success")

    except ValueError as error:
        flash(str(error), "error")
        return dashboard_redirect(expense_id)

    except sqlite3.Error:
        app.logger.exception("Unable to update expense")
        flash("Unable to update expense. Please try again.", "error")
        return dashboard_redirect(expense_id)

    return dashboard_redirect()


@app.route("/expenses/delete/<int:expense_id>", methods=["POST"])
def remove_expense(expense_id):
    try:
        delete_expense(expense_id)
        flash("Expense deleted successfully.", "success")

    except ValueError as error:
        flash(str(error), "error")

    except sqlite3.Error:
        app.logger.exception("Unable to delete expense")
        flash("Unable to delete expense. Please try again.", "error")

    return dashboard_redirect()


@app.route("/budget", methods=["POST"])
def update_budget():
    month = request.form.get("month", "")
    amount = request.form.get("budget", "")

    try:
        set_monthly_budget(month, amount)
        flash("Monthly budget updated successfully.", "success")

    except ValueError as error:
        flash(str(error), "error")

    except sqlite3.Error:
        app.logger.exception("Unable to update budget")
        flash("Unable to save budget. Please try again.", "error")

    return dashboard_redirect()


@app.errorhandler(sqlite3.Error)
def handle_database_error(error):
    app.logger.error("Database error: %s", error)

    return "A database error occurred. Please try again.", 500


if __name__ == "__main__":
    app.run(debug=False)
