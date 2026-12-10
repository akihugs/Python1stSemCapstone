# Personal Expense Tracker & Budget Advisor

A beginner-friendly Python capstone project for recording expenses and income, setting monthly category budgets, and reviewing spending with charts and a short insights report.

## Setup

Install Python 3, then install the three libraries used for data analysis and charts:

```bash
python -m pip install -r requirements.txt
```

Run the program from this folder:

```bash
python main.py
```

## Features

- Add expense and income records with a date, category, amount, and description.
- Save transactions in `transactions.csv` and budgets in `budgets.csv`.
- Set monthly category budgets and see an alert when spending goes over a limit.
- Use Pandas to clean and group saved transaction data and NumPy for summary statistics.
- Create charts for monthly spending by category, spending versus income, and transaction sizes.
- Save written findings in `insights.txt`.
- Includes basic input validation to help prevent incorrect transaction entries.

Charts and the insights file are created in this folder after choosing option 5. The charts need enough matching transaction data to display each view.


## Concepts demonstrated

The project uses functions, a menu loop, input checks, lists, dictionaries, list comprehensions, a recursive total function, classes, inheritance, method overriding, a custom exception, CSV files, and a lambda sort key in the analysis step.


My first contribution to Python1stSemCapstone!


My Contribution
