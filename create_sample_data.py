import csv
import os
from datetime import date, timedelta

folder = os.path.dirname(os.path.abspath(__file__))
file_path = os.path.join(folder, "sample_transactions.csv")

categories = ["Food", "Travel", "Books", "Bills"]
rows = []
today = date.today()

# Make 60 small example records for project demonstrations.
for number in range(60):
    day = today - timedelta(days=number * 3)
    if number % 5 == 0:
        kind = "Income"
        category = "Allowance"
        amount = 5000 + number * 10
        description = "Monthly allowance"
    else:
        kind = "Expense"
        category = categories[number % len(categories)]
        amount = 100 + (number * 37) % 900
        description = "Sample purchase"
    rows.append({
        "date": day.strftime("%Y-%m-%d"),
        "kind": kind,
        "category": category,
        "amount": f"{amount:.2f}",
        "description": description,
    })

with open(file_path, "w", newline="", encoding="utf-8") as file:
    writer = csv.DictWriter(file, fieldnames=["date", "kind", "category", "amount", "description"])
    writer.writeheader()
    writer.writerows(rows)

print("Created sample_transactions.csv with 60 example records.")
print("Copy the rows into transactions.csv if you want to use them in the tracker.")
