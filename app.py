
import os
import secrets
import sqlite3

from datetime import date
from decimal import Decimal
from functools import wraps

from flask import (
    Flask,
    render_template,
    request,
    redirect,
    url_for,
    flash,
    session,
    g,
    abort
)

from database import init_db

from auth_service import (
    register_user,
    authenticate_user,
    get_user
)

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

app.config.update(
    SESSION_COOKIE_HTTPONLY=True,
    SESSION_COOKIE_SAMESITE="Lax",
    SESSION_COOKIE_SECURE=os.environ.get("HTTPS_ONLY") == "1"
)

init_db()


def csrf_token():
    if "csrf_token" not in session:
        session["csrf_token"] = secrets.token_hex(32)

    return session["csrf_token"]


app.jinja_env.globals["csrf_token"] = csrf_token


@app.before_request
def prepare_request():
    user_id = session.get("user_id")

    g.user = get_user(user_id) if user_id is not None else None

    if user_id is not None and g.user is None:
        session.clear()

    if request.method == "POST":
        expected_token = session.get("csrf_token", "")
        submitted_token = request.form.get("csrf_token", "")

        if not expected_token or not secrets.compare_digest(
            expected_token.encode(), submitted_token.encode()
        ):
            abort(400, description="Invalid form submission. Refresh the page and try again.")


def login_required(view):
    @wraps(view)
    def wrapped_view(*args, **kwargs):
        if g.user is None:
            return redirect(url_for("login"))

        return view(*args, **kwargs)

    return wrapped_view


@app.after_request
def prevent_private_page_caching(response):
    if request.endpoint != "static":
        response.headers["Cache-Control"] = "no-store"

    return response


@app.template_filter("money")
def format_money(paise):
    if paise is None:
        return "Not set"

    amount = Decimal(abs(paise)) / 100
    sign = "-" if paise < 0 else ""

    return f"{sign}₹{amount:,.2f}"


@app.route("/register", methods=["GET", "POST"])
def register():
    if g.user is not None:
        return redirect(url_for("index"))

    username = ""

    if request.method == "POST":
        username = request.form.get("username", "")
        password = request.form.get("password", "")
        confirm_password = request.form.get("confirm_password", "")

        try:
            register_user(username, password, confirm_password)

            flash("Account created successfully. Please log in.", "success")
            return redirect(url_for("login"))

        except ValueError as error:
            flash(str(error), "error")

    return render_template("register.html", username=username)


@app.route("/login", methods=["GET", "POST"])
def login():
    if g.user is not None:
        return redirect(url_for("index"))

    username = ""

    if request.method == "POST":
        username = request.form.get("username", "")
        password = request.form.get("password", "")

        try:
            user = authenticate_user(username, password)

            session.clear()
            session["user_id"] = user["id"]

            flash("Logged in successfully.", "success")
            return redirect(url_for("index"))

        except ValueError as error:
            flash(str(error), "error")

    return render_template("login.html", username=username)


@app.route("/logout", methods=["POST"])
@login_required
def logout():
    session.clear()

    flash("You have been logged out.", "success")
    return redirect(url_for("login"))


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
@login_required
def index():
    user_id = g.user["id"]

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
            user_id, search, category, start_date, end_date
        )

    except ValueError as error:
        flash(str(error), "error")
        expenses = get_expenses(user_id)

        search = ""
        category = ""
        start_date = ""
        end_date = ""

    try:
        budget = get_monthly_budget(user_id, month)

    except ValueError as error:
        flash(str(error), "error")

        month = date.today().strftime("%Y-%m")
        budget = get_monthly_budget(user_id, month)

    if edit_id is not None:
        try:
            editing_expense = get_expense(user_id, edit_id)

        except ValueError as error:
            flash(str(error), "error")

    return render_template(
        "index.html",
        expenses=expenses,
        summary=get_summary(user_id),
        budget=budget,
        categories=CATEGORIES,
        editing_expense=editing_expense,
        search=search,
        selected_category=category,
        start_date=start_date,
        end_date=end_date,
        selected_month=month,
        today=date.today().isoformat(),
        current_user=g.user
    )


@app.route("/expenses/add", methods=["POST"])
@login_required
def create_expense():
    try:
        add_expense(g.user["id"], **expense_form_data())

        flash("Expense added successfully.", "success")

    except ValueError as error:
        flash(str(error), "error")

    except sqlite3.Error:
        app.logger.exception("Unable to add expense")
        flash("Unable to save expense. Please try again.", "error")

    return dashboard_redirect()


@app.route("/expenses/edit/<int:expense_id>", methods=["POST"])
@login_required
def edit_expense(expense_id):
    try:
        update_expense(
            g.user["id"], expense_id, **expense_form_data()
        )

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
@login_required
def remove_expense(expense_id):
    try:
        delete_expense(g.user["id"], expense_id)

        flash("Expense deleted successfully.", "success")

    except ValueError as error:
        flash(str(error), "error")

    except sqlite3.Error:
        app.logger.exception("Unable to delete expense")
        flash("Unable to delete expense. Please try again.", "error")

    return dashboard_redirect()


@app.route("/budget", methods=["POST"])
@login_required
def update_budget():
    month = request.form.get("month", "")
    amount = request.form.get("budget", "")

    try:
        set_monthly_budget(g.user["id"], month, amount)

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
