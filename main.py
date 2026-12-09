from datetime import datetime
from models import Expense, Income, InvalidTransactionError
import storage
import analysis


def recursive_total(values):
    """Add amounts using a small beginner-friendly recursive example."""
    if len(values) == 0:
        return 0
    return values[0] + recursive_total(values[1:])


def ask_transaction():
    kind = input("Expense or income? (E/I): ").strip().upper()
    if kind not in ("E", "I"):
        print("Please enter E for expense or I for income.")
        return
    date_text = input("Date (YYYY-MM-DD, blank for today): ").strip()
    if not date_text:
        date_text = datetime.today().strftime("%Y-%m-%d")
    try:
        datetime.strptime(date_text, "%Y-%m-%d")
        amount = input("Amount: ").strip()
        category = input("Category: ").strip() or "General"
        description = input("Description: ").strip()
        transaction_class = Expense if kind == "E" else Income
        item = transaction_class(date_text, category, amount, description)
        rows = storage.load_transactions()
        rows.append(item.to_row())
        storage.save_transactions(rows)
        print(item.label() + " recorded.")
        check_budget(item, rows)
    except ValueError:
        print("Please enter a date in YYYY-MM-DD format.")
    except InvalidTransactionError as error:
        print(error)


def check_budget(item, rows):
    if item.kind != "Expense":
        return
    budgets = storage.load_budgets()
    if item.category in budgets:
        spent = sum(float(row["amount"]) for row in rows
                    if row["kind"] == "Expense" and row["category"] == item.category
                    and row["date"].startswith(datetime.today().strftime("%Y-%m")))
        if spent > budgets[item.category]:
            print(f"Budget alert: {item.category} spending is over its monthly limit!")


def set_budget():
    category = input("Category for budget: ").strip()
    try:
        limit = float(input("Monthly limit: ").strip())
        if not category or limit <= 0:
            print("Enter a category and a limit greater than zero.")
            return
        budgets = storage.load_budgets()
        budgets[category] = limit
        storage.save_budgets(budgets)
        print(f"Monthly budget for {category} saved.")
    except ValueError:
        print("Please enter a valid number for the budget.")


def show_transactions():
    rows = storage.load_transactions()
    if not rows:
        print("No transactions recorded yet.")
        return
    print("\nDate        Type     Category        Amount      Description")
    categories = set(row["category"] for row in rows)
    print("Categories recorded:", ", ".join(sorted(categories)))
    for row in rows:
        details = (row["date"], row["kind"], row["category"], float(row["amount"]), row["description"])
        print(f"{details[0]:<11} {details[1]:<8} {details[2]:<15} "
              f"{details[3]:>9.2f}  {details[4]}")
    expenses = [float(row["amount"]) for row in rows if row["kind"] == "Expense"]
    incomes = [float(row["amount"]) for row in rows if row["kind"] == "Income"]
    print(f"Total expenses: {recursive_total(expenses):.2f}")
    print(f"Total income: {recursive_total(incomes):.2f}")


def show_budgets():
    budgets = storage.load_budgets()
    if not budgets:
        print("No budgets set yet.")
        return
    rows = storage.load_transactions()
    month = datetime.today().strftime("%Y-%m")
    for category, limit in sorted(budgets.items(), key=lambda item: item[0]):
        spent = sum(float(row["amount"]) for row in rows
                    if row["kind"] == "Expense" and row["category"] == category
                    and row["date"].startswith(month))
        status = "OVER LIMIT" if spent > limit else "within limit"
        print(f"{category}: spent {spent:.2f} / {limit:.2f} ({status})")


def make_report():
    data = analysis.prepare_data(storage.load_transactions())
    analysis.make_charts(data)
    analysis.write_insights(data)
    print("Charts, when data is available, are saved as PNG files.")


def main():
    while True:
        print("\nPERSONAL EXPENSE TRACKER & BUDGET ADVISOR")
        print("1. Add expense or income")
        print("2. View transactions and totals")
        print("3. Set monthly category budget")
        print("4. Check monthly budgets")
        print("5. Create charts and insights")
        print("6. Exit")
        choice = input("Choose 1-6: ").strip()
        if choice == "1":
            ask_transaction()
        elif choice == "2":
            show_transactions()
        elif choice == "3":
            set_budget()
        elif choice == "4":
            show_budgets()
        elif choice == "5":
            make_report()
        elif choice == "6":
            print("Goodbye!")
            break
        else:
            print("Please choose a number from 1 to 6.")


if __name__ == "__main__":
    main()
