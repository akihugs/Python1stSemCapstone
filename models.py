class InvalidTransactionError(Exception):
    """Raised when a transaction has invalid information."""


class Transaction:
    def __init__(self, date, category, amount, description):
        self.date = date
        self.category = category
        self.amount = amount
        self.description = description

    @property
    def amount(self):
        return self._amount

    @amount.setter
    def amount(self, value):
        try:
            number = float(value)
        except (ValueError, TypeError):
            raise InvalidTransactionError("Please enter a valid number.")
        if number <= 0:
            raise InvalidTransactionError("Amount must be greater than zero.")
        self._amount = number

    def to_row(self):
        return {
            "date": self.date,
            "kind": self.kind,
            "category": self.category,
            "amount": f"{self.amount:.2f}",
            "description": self.description,
        }

    def label(self):
        return "Transaction"


class Expense(Transaction):
    kind = "Expense"

    def label(self):
        return "Money spent"


class Income(Transaction):
    kind = "Income"

    def label(self):
        return "Money received"
