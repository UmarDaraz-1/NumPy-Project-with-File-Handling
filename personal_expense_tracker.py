import json
from datetime import datetime
from tabulate import tabulate

class Expense:
    def __init__(self, amount, category, date, note=""):
        self.amount = float(amount)  # ensure always float
        self.category = category
        self.date = date
        self.note = note

    def to_dict(self):
        return {
            "amount": self.amount,
            "category": self.category,
            "date": self.date,
            "note": self.note
        }

    @classmethod
    def from_dict(cls, expense_dict):
        return cls(
            expense_dict["amount"],
            expense_dict["category"],
            expense_dict["date"],
            expense_dict.get("note", "")  # safe default
        )


class Tracker:
    def __init__(self, filename="expenses.json"):
        self.filename = filename
        self.expenses = self.load_expenses()

    def load_expenses(self):
        try:
            with open(self.filename, "r") as file:
                expenses_data = json.load(file)
                return [Expense.from_dict(expense_dict) for expense_dict in expenses_data]
        except FileNotFoundError:
            return []

    def save_expenses(self):
        expenses_data = [expense.to_dict() for expense in self.expenses]
        with open(self.filename, "w") as file:
            json.dump(expenses_data, file, indent=4)

    def add_expense(self):
        amount = float(input("Enter the amount: "))
        category = input("Enter the category: ")
        date = input("Enter date (YYYY-MM-DD): ")
        note = input("Enter note: ")
        expense = Expense(amount, category, date, note)
        self.expenses.append(expense)
        self.save_expenses()
        print("✅ Expense Added!")

    def view_expenses(self):
        if not self.expenses:
            print("No expenses recorded yet.")
            return
        expenses_table = [[expense.date, expense.category, expense.amount, expense.note] for expense in self.expenses]
        expenses_table.sort(key=lambda x: x[0])
        print(tabulate(expenses_table, headers=["Date", "Category", "Amount", "Note"]))

    def filters_by_category(self):
        category = input("Enter Category: ")
        filtered_expenses = [expense for expense in self.expenses if expense.category.lower() == category.lower()]
        if not filtered_expenses:
            print("No expenses found in this category.")
            return
        expenses_table = [[expense.date, expense.category, expense.amount, expense.note] for expense in filtered_expenses]
        print(tabulate(expenses_table, headers=["Date", "Category", "Amount", "Note"]))

    def filter_by_date(self):
        start_date = input("Enter start date (YYYY-MM-DD): ")
        end_date = input("Enter end date (YYYY-MM-DD): ")
        try:
            start = datetime.strptime(start_date, "%Y-%m-%d")
            end = datetime.strptime(end_date, "%Y-%m-%d")
        except ValueError:
            print("❌ Invalid date format. Please use YYYY-MM-DD.")
            return

        filtered_expenses = [
            expense for expense in self.expenses
            if start <= datetime.strptime(expense.date, "%Y-%m-%d") <= end
        ]

        if not filtered_expenses:
            print("No expenses found in this date range.")
            return
        expenses_table = [[expense.date, expense.category, expense.amount, expense.note] for expense in filtered_expenses]
        print(tabulate(expenses_table, headers=["Date", "Category", "Amount", "Note"]))

    def generate_report(self):
        if not self.expenses:
            print("No expenses to report.")
            return

        category_totals = {}
        for expense in self.expenses:
            category_totals[expense.category] = category_totals.get(expense.category, 0) + expense.amount

        print("\n📊 Total spent per category:")
        for category, total in category_totals.items():
            print(f"{category}: {total:.2f}")

        highest_expense = max(self.expenses, key=lambda x: x.amount)
        lowest_expense = min(self.expenses, key=lambda x: x.amount)
        print(f"\n💰 Highest Expense: {highest_expense.amount:.2f} on {highest_expense.date} ({highest_expense.category})")
        print(f"🪙 Lowest Expense: {lowest_expense.amount:.2f} on {lowest_expense.date} ({lowest_expense.category})")


def main():
    tracker = Tracker()
    while True:
        print("\n📌 Personal Expense Tracker")
        print("1. Add Expense")
        print("2. View Expenses")
        print("3. Filter by Category")
        print("4. Filter by Date")
        print("5. Generate Report")
        print("6. Exit")

        choice = input("Choose option: ")
        if choice == "1":
            tracker.add_expense()
        elif choice == "2":
            tracker.view_expenses()
        elif choice == "3":
            tracker.filters_by_category()
        elif choice == "4":
            tracker.filter_by_date()
        elif choice == "5":
            tracker.generate_report()
        elif choice == "6":
            print("👋 Exiting... Goodbye!")
            break
        else:
            print("❌ Invalid option. Please choose again.")


if __name__ == "__main__":
    main()
