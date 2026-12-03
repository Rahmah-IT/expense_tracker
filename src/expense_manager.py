from src.models import Expense
from src.database import Database

class ExpenseManager:
    def __init__(self):
        self.expenses = []

    def add_expense(self, amount, category, date,
                    description="", save_to="file"):
        expense = Expense(amount, category, date, description)

        if save_to in ("database", "both"):
            db = Database()
            db.save_expense(date, category, amount, description)

        if save_to in ("file", "both"):
            self.expenses.append(expense)

        return expense
    def get_database_expenses(self):
        db = Database()
        rows = db.load_expenses()

        return [
            Expense(
                float(row["amount"]),
                row["category"],
                str(row["date"]),
                row["description"] or ""
            )
            for row in rows
        ]
    def get_all(self):
        return list(self.expenses)

    def filter_expenses(self, category=None, start_date=None, end_date=None, source="file"):
        if source == "database":
            results = self.get_database_expenses()
        else:
            results = self.expenses
        if category:
            results = [e for e in results if e.category.lower() == category.lower()]
        if start_date:
            results = [e for e in results if e.date >= start_date]
        if end_date:
            results = [e for e in results if e.date <= end_date]
        return results

    def total(self, expenses=None):
        items = self.expenses if expenses is None else expenses
        return sum(e.amount for e in items)