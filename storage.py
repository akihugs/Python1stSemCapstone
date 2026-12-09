import csv
import os
from datetime import datetime

FOLDER = os.path.dirname(os.path.abspath(__file__))
TRANSACTION_FILE = os.path.join(FOLDER, "transactions.csv")
BUDGET_FILE = os.path.join(FOLDER, "budgets.csv")
FIELDS = ["date", "kind", "category", "amount", "description"]


def load_transactions():
    if not os.path.exists(TRANSACTION_FILE):
        return []
    with open(TRANSACTION_FILE, "r", newline="", encoding="utf-8") as file:
        return list(csv.DictReader(file))


def save_transactions(rows):
    with open(TRANSACTION_FILE, "w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=FIELDS)
        writer.writeheader()
        writer.writerows(rows)


def load_budgets():
    budgets = {}
    if os.path.exists(BUDGET_FILE):
        with open(BUDGET_FILE, "r", newline="", encoding="utf-8") as file:
            for row in csv.DictReader(file):
                try:
                    budgets[row["category"]] = float(row["limit"])
                except (ValueError, KeyError):
                    continue
    return budgets


def save_budgets(budgets):
    with open(BUDGET_FILE, "w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=["category", "limit"])
        writer.writeheader()
        for category, limit in budgets.items():
            writer.writerow({"category": category, "limit": limit})
