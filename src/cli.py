from datetime import datetime
from src.expense_manager import ExpenseManager
from src.storage import Storage


class CLIUserInterface:
    def __init__(self):
        self.storage = Storage()
        self.manager = ExpenseManager()
        self.manager.expenses = self.storage.load()

    def print_menu(self):
        print("\nWelcome to Expense Tracker")
        print("1. Add Expense")
        print("2. View Expenses")
        print("3. Filter Expenses")
        print("4. Export to CSV")
        print("5. Exit")

    def get_choice(self):
        return input("Choose an option (1-5): ")

    def add_expense(self):
        try:
            amount = float(input("Amount: "))
        except ValueError:
            print("Invalid amount.")
            return
        category = input("Category: ")
        date = input("Date (YYYY-MM-DD): ")
        try:
            datetime.strptime(date, "%Y-%m-%d")
        except ValueError:
            print("Invalid date format. Use YYYY-MM-DD.")
            return
        description = input("Description (optional): ")
        print("1. Save to File")
        print("2. Save to Database")
        print("3. Save to Both")

        choice = input("Choose storage option (1-3): ")

        options = {
            "1": "file",
            "2": "database",
            "3": "both"
        }

        if choice not in options:
            print("Invalid option.")
            return

        save_to = options[choice]

        self.manager.add_expense(
            amount, category, date, description, save_to
        )

        if save_to in ("file", "both"):
            self.storage.save(self.manager.get_all())

        print("Expense added successfully!")

    def show_expenses(self, expenses):
        if not expenses:
            print("No expenses found.")
            return
        for e in expenses:
            print(e)
        print(f"Total: {self.manager.total(expenses):.2f}")

    def filter_expenses(self):
        print("1. Filter from File")
        print("2. Filter from Database")
        choice = input("Choose data source (1-2): ")

        if choice == "1":
            source = "file"
        elif choice == "2":
            source = "database"
        else:
            print("Invalid option.")
            return

        category = input("Category (leave empty to skip): ")
        start = input("Start date YYYY-MM-DD: ")
        end = input("End date YYYY-MM-DD: ")

        results = self.manager.filter_expenses(
            category or None, start or None,
            end or None, source
        )
        self.show_expenses(results)

    def export_csv(self):
        print("1. Export from File")
        print("2. Export from Database")

        choice = input("Choose data source (1-2): ")

        if choice == "1":
            expenses = self.manager.get_all()
        elif choice == "2":
            expenses = self.manager.get_database_expenses()
        else:
            print("Invalid option.")
            return

        self.storage.export_csv(expenses)
        print("Exported to expenses.csv")

    def run(self):
        while True:
            self.print_menu()
            choice = self.get_choice()
            if choice == "1":
                self.add_expense()
            elif choice == "2":
                self.view_expenses()
            elif choice == "3":
                self.filter_expenses()
            elif choice == "4":
                self.export_csv()
            elif choice == "5":
                print("Goodbye")
                break
            else:
                print("Invalid option, please try again.")

    def view_expenses(self):
        print("1. View from File")
        print("2. View from Database")

        choice = input("Choose data source (1-2): ")

        if choice == "1":
            self.show_expenses(self.manager.get_all())

        elif choice == "2":
            self.show_expenses(
                self.manager.get_database_expenses()
            )

        else:
            print("Invalid option.")