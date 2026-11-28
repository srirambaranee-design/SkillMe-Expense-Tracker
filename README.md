# Python Expense Tracker – PyAnalytics

A Python-based Expense Tracker developed as part of the **SkillMe Python Engineering Internship**.

## Project Description

PyAnalytics is an expense management application that helps users store, manage, analyse, and track expenses using Python, CSV files, SQLite databases, Object-Oriented Programming, and Flask.

The project was developed across four weeks, progressing from basic CSV processing to a web-based expense dashboard with automated testing.

## Features

### Week 1 – CSV Basics
- Load expense records from a CSV file.
- Display all expense records.
- Calculate total spending.
- Calculate category-wise spending.
- Identify the biggest expense.

### Week 2 – Classes, Modules and Clean Data
- Implement `Expense` and `ExpenseTracker` classes.
- Add new expenses.
- Search expenses by description (case-insensitive).
- Detect invalid records and count skipped rows.
- Export category totals to a JSON report.
- Organise code into separate Python modules.

### Week 3 – SQLite and Error Handling
- Store expenses in an SQLite database.
- Automatically create the database table if it does not exist.
- Import expense records from CSV files.
- Prevent duplicate expense imports.
- Calculate category-wise totals using SQL `GROUP BY`.
- Filter expense summaries by month.
- Add expenses through command-line arguments.
- Use `argparse` to provide `import`, `summary`, and `add` commands.
- Handle missing files, incorrect CSV columns, and invalid amounts.
- Use parameterized SQL queries to protect database operations.

### Week 4 – Web Dashboard, Tests and Demo
- Build a web dashboard using Flask.
- Display total expenses.
- Display category-wise expense summaries.
- View all expense records in a table.
- Filter expenses by month.
- Add new expenses using a web form.
- Validate expense details and reject invalid amounts.
- Display success and error messages.
- Write automated tests using pytest.

## Project Structure

```text
SkillMe_Internship/
│
├── app.py
├── main.py
├── tracker.py
├── storage.py
├── db.py
├── report.py
├── report.json
├── test_app.py
├── requirements.txt
├── README.md
├── .gitignore
│
├── data/
│   └── expenses.csv
│
└── templates/
    ├── index.html
    └── expenses.html
```

The SQLite database (`expenses.db`) is created locally when the application uses it.

## Requirements

- Python 3
- SQLite3
- Flask
- pytest

## Installation

Clone or download the project repository.

Open the project folder in the terminal.

Install the required packages:

```bash
py -m pip install -r requirements.txt
```

## How to Run the Command-Line Application

### Display available commands

```bash
py main.py --help
```

### Import expenses from CSV

```bash
py main.py import data/expenses.csv
```

### Display all category summaries

```bash
py main.py summary
```

### Display monthly summary

```bash
py main.py summary --month 2026-11
```

### Add a new expense

```bash
py main.py add --date 2026-11-22 --category Food --description "Breakfast" --amount 150
```

## How to Run the Web Dashboard

Start the Flask application:

```bash
py -m flask --app app run
```

Open the following address in your web browser:

http://127.0.0.1:5000

The dashboard provides:
- Total expense information.
- Category-wise expense summaries.
- Recent expense records.
- A link to the expense management page.

### Add an Expense

1. Open the Expenses page.
2. Enter the date.
3. Enter the category.
4. Enter the description.
5. Enter the amount.
6. Click **Add Expense**.

Invalid expense details are rejected with an error message.

### Filter Expenses

Use the month filter on the Expenses page to view records for a selected month.

## Automated Testing

The project uses pytest to test the Flask application.

Run the tests using:

```bash
py -m pytest -v
```

### Test Cases

1. Dashboard page loads successfully.
2. Expenses page loads successfully.
3. Invalid expense amounts are rejected.
4. Invalid month formats are rejected.

**Current Test Result: 4 passed**

## CSV Format

Expense records are imported from CSV files using these columns:

- Date
- Category
- Description
- Amount

Example:

```csv
Date,Category,Description,Amount
2026-11-22,Food,Breakfast,150
2026-11-23,Travel,Bus fare,100
```

## Technologies Used

- Python
- Flask
- SQLite
- SQL
- CSV
- JSON
- HTML
- CSS
- Jinja2
- Object-Oriented Programming
- Argparse
- Pytest
- Git
- GitHub

## Internship Details

**Program:** SkillMe Python Engineering Internship

**Project:** PyAnalytics – Local Automation & Data Processing Hub

**Week 1:** Read a CSV and Summarise It

**Week 2:** Classes, Modules and Clean Data

**Week 3:** Save to SQLite and Handle Errors

**Week 4:** Web Dashboard, Tests and Demo

## Author

Developed as part of the SkillMe Python Engineering Internship.