
from flask import Flask, render_template, request, redirect, url_for, flash
from datetime import datetime
from math import isfinite

from db import get_all, add_expense, totals_by_category

app = Flask(__name__)
app.config["SECRET_KEY"] = "pyanalytics-local-secret"


# Home dashboard
@app.route("/")
def dashboard():
    expenses = get_all()

    total = sum(expense[3] for expense in expenses)
    category_totals = dict(totals_by_category())

    return render_template(
        "index.html",
        total=total,
        category_totals=category_totals,
        expenses=expenses,
        expense_count=len(expenses)
    )


# View expenses with monthly filter
@app.route("/expenses")
def expenses_page():
    expenses = get_all()
    month = request.args.get("month", "").strip()

    if month:
        try:
            datetime.strptime(month, "%Y-%m")
            expenses = [
                expense for expense in expenses
                if expense[0].startswith(month)
            ]
        except ValueError:
            flash("Month must use YYYY-MM format.")
            month = ""

    return render_template(
        "expenses.html",
        expenses=expenses,
        month=month
    )


# Add a new expense
@app.route("/add", methods=["POST"])
def add():
    date = request.form.get("date", "").strip()
    category = request.form.get("category", "").strip()
    description = request.form.get("description", "").strip()
    amount_text = request.form.get("amount", "").strip()

    try:
        datetime.strptime(date, "%Y-%m-%d")

        amount = float(amount_text)

        if not category or not description:
            raise ValueError
        if not isfinite(amount) or amount < 0:
            raise ValueError
    except ValueError:
        flash("Please enter valid expense details.")
        return redirect(url_for("expenses_page"))

    add_expense(
        date,
        category.title(),
        description,
        amount
    )

    flash("Expense added successfully!")
    return redirect(url_for("expenses_page"))


if __name__ == "__main__":
    app.run(debug=True)
