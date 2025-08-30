import datetime


class Expense:
    def __init__(self, name, amount, category, date):
        self.name = name
        self.amount = amount
        self.category = category
        self.date = date

    def __str__(self):
        return f"{self.date} | {self.name} | {self.category} | Rs.{self.amount}"

def add_expense(expenses):
    try:
        name = input("Enter expense name: ")
        amount = float(input("Enter amount: "))
        if amount < 0:
            print("❌ Amount cannot be negative.")
            return
        category = input("Enter category (Food, Travel, Shopping, etc): ")
        date = datetime.date.today()

        expense = Expense(name, amount, category, date)
        expenses.append(expense)

        # Save to file
        with open("expenses.txt", "a") as f:
            f.write(str(expense) + "\n")

        print("✅ Expense added successfully!")

    except ValueError:
        print("❌ Invalid amount. Please enter a number.")


def view_expenses():
    try:
        with open("expenses.txt", "r") as f:
            data = f.readlines()
            if not data:
                print("No expenses recorded yet.")
                return
            print("\n--- All Expenses ---")
            for line in data:
                print(line.strip())
    except FileNotFoundError:
        print("No expense file found yet.")


def monthly_summary(expenses):
    total = 0
    for exp in expenses:
        total += exp.amount
    print(f"\n📅 Total Monthly Expenses = Rs.{total}")


def main():
    expenses = []
    while True:
        print("\n--- Expense Tracker ---")
        print("1. Add Expense")
        print("2. View Expenses")
        print("3. Monthly Summary")
        print("4. Exit")

        choice = input("Enter choice: ")
        if choice == "1":
            add_expense(expenses)
        elif choice == "2":
            view_expenses()
        elif choice == "3":
            monthly_summary(expenses)
        elif choice == "4":
            print("Goodbye!")
            break
        else:
            print("Invalid choice. Try again.")

if __name__ == "__main__":
    main()
