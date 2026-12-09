import os
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

FOLDER = os.path.dirname(os.path.abspath(__file__))


def prepare_data(rows):
    """Load saved rows into Pandas and clean basic missing or duplicate data."""
    data = pd.DataFrame(rows)
    if data.empty:
        return data
    data = data.drop_duplicates()
    data["date"] = pd.to_datetime(data["date"], errors="coerce")
    data["amount"] = pd.to_numeric(data["amount"], errors="coerce")
    data = data.dropna(subset=["date", "amount", "kind", "category"])
    data = data[data["amount"] > 0]
    return data


def make_charts(data):
    if data.empty:
        print("Add some transactions before creating charts.")
        return

    expenses = data[data["kind"] == "Expense"].copy()
    income = data[data["kind"] == "Income"].copy()

    if not expenses.empty:
        expenses["month"] = expenses["date"].dt.to_period("M").astype(str)
        monthly = expenses.groupby(["month", "category"])["amount"].sum().unstack(fill_value=0)
        monthly.plot(kind="bar", title="Monthly spending by category")
        plt.ylabel("Amount")
        plt.tight_layout()
        plt.savefig(os.path.join(FOLDER, "spending_by_category.png"))
        plt.close()

        plt.hist(expenses["amount"], bins=10, color="steelblue", edgecolor="black")
        plt.title("Transaction sizes")
        plt.xlabel("Amount")
        plt.ylabel("Number of transactions")
        plt.tight_layout()
        plt.savefig(os.path.join(FOLDER, "transaction_sizes.png"))
        plt.close()

    data["month"] = data["date"].dt.to_period("M").astype(str)
    monthly_flow = data.groupby(["month", "kind"])["amount"].sum().unstack(fill_value=0)
    monthly_flow.plot(kind="line", marker="o", title="Spending vs income over time")
    plt.ylabel("Amount")
    plt.tight_layout()
    plt.savefig(os.path.join(FOLDER, "spending_vs_income.png"))
    plt.close()


def write_insights(data):
    if data.empty:
        message = "No valid transaction data is available yet."
    else:
        expenses = data[data["kind"] == "Expense"]
        income = data[data["kind"] == "Income"]
        total_spent = float(np.sum(expenses["amount"]))
        total_income = float(np.sum(income["amount"]))
        average = float(np.mean(expenses["amount"])) if not expenses.empty else 0
        if expenses.empty:
            top_category = "No expense category recorded"
        else:
            top_category = expenses.groupby("category")["amount"].sum().idxmax()
        message = (
            f"Total income: {total_income:.2f}\nTotal expenses: {total_spent:.2f}\n"
            f"Average expense: {average:.2f}\nHighest spending category: {top_category}\n"
            f"Net amount: {total_income - total_spent:.2f}\n"
            f"NumPy expense standard deviation: {float(np.std(expenses['amount'])) if not expenses.empty else 0:.2f}"
        )
    with open(os.path.join(FOLDER, "insights.txt"), "w", encoding="utf-8") as file:
        file.write(message + "\n")
    print("Insights saved to insights.txt")
