from flask import Flask, render_template, request, redirect
import csv
import os

app = Flask(__name__)

FILE = "expenses.csv"


def read_expenses():
    data = []
    if os.path.exists(FILE):
        with open(FILE, newline="") as f:
            reader = csv.DictReader(f)
            data = list(reader)
    return data


def add_expense(row):
    file_exists = os.path.exists(FILE)

    with open(FILE, "a", newline="") as f:
        fieldnames = ["date", "category", "amount", "note"]
        writer = csv.DictWriter(f, fieldnames=fieldnames)

        if not file_exists:
            writer.writeheader()

        writer.writerow(row)


@app.route("/", methods=["GET", "POST"])
def index():
    if request.method == "POST":
        row = {
            "date": request.form["date"],
            "category": request.form["category"],
            "amount": request.form["amount"],
            "note": request.form["note"],
        }
        add_expense(row)
        return redirect("/")

    expenses = read_expenses()
    total = sum(float(e["amount"]) for e in expenses) if expenses else 0

    return render_template("index.html", expenses=expenses, total=total)


if __name__ == "__main__":
    app.run(debug=True)
