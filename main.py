
import csv
import os
from datetime import datetime
from decimal import Decimal, InvalidOperation

DATA_DIR = "data"
FILE_PATH = os.path.join(DATA_DIR, "expenses.csv")

FIELDNAMES = ["id", "date", "category", "description", "amount"]


def initialize_file():
    os.makedirs(DATA_DIR, exist_ok=True)

    if not os.path.exists(FILE_PATH):
        with open(FILE_PATH, "w", newline="") as file:
            writer = csv.DictWriter(file, fieldnames=FIELDNAMES)
            writer.writeheader()


def load_expenses():
    initialize_file()

    with open(FILE_PATH, "r", newline="") as file:
        reader = csv.DictReader(file)
        return list(reader)


def save_expenses(expenses):
    with open(FILE_PATH, "w", newline="") as file:
        writer = csv.DictWriter(file, fieldnames=FIELDNAMES)
        writer.writeheader()
        writer.writerows(expenses)


def add_expense():
    expenses = load_expenses()

    print("\n--- ADD NEW EXPENSE ---")

    category = input("Category: ").strip()
    description = input("Description: ").strip()

    if not category or not description:
        print("Category and description cannot be empty.")
        return

    try:
        amount = Decimal(input("Amount: ").strip())

        if not amount.is_finite() or amount <= 0:
            print("Amount must be a positive number.")
            return

    except InvalidOperation:
        print("Please enter a valid amount.")
        return

    expense_date = input(
        "Date (YYYY-MM-DD, press Enter for today): "
    ).strip()

    if not expense_date:
        expense_date = datetime.today().strftime("%Y-%m-%d")
    else:
        try:
            datetime.strptime(expense_date, "%Y-%m-%d")
        except ValueError:
            print("Invalid date format.")
            return

    new_id = max(
        (int(item["id"]) for item in expenses),
        default=0
    ) + 1

    expense = {
        "id": new_id,
        "date": expense_date,
        "category": category,
        "description": description,
        "amount": str(amount)
    }

    expenses.append(expense)
    save_expenses(expenses)

    print("Expense added successfully!")


def view_expenses():
    expenses = load_expenses()

    print("\n--- ALL EXPENSES ---")

    if not expenses:
        print("No expenses recorded yet.")
        return

    for expense in expenses:
        print(
            f"ID: {expense['id']} | "
            f"Date: {expense['date']} | "
            f"Category: {expense['category']} | "
            f"Description: {expense['description']} | "
            f"Amount: {expense['amount']}"
        )


def show_summary():
    expenses = load_expenses()

    if not expenses:
        print("No expenses available.")
        return

    total = sum(
        (Decimal(item["amount"]) for item in expenses),
        Decimal("0")
    )

    categories = {}

    for expense in expenses:
        category = expense["category"]

        categories[category] = (
            categories.get(category, Decimal("0"))
            + Decimal(expense["amount"])
        )

    print("\n--- EXPENSE SUMMARY ---")
    print(f"Total expenses: {total:.2f}")

    print("\nCategory breakdown:")

    for category, amount in categories.items():
        print(f"{category}: {amount:.2f}")


def delete_expense():
    expenses = load_expenses()

    if not expenses:
        print("No expenses to delete.")
        return

    try:
        expense_id = int(input("Enter expense ID: "))
    except ValueError:
        print("Please enter a valid ID.")
        return

    updated_expenses = [
        item for item in expenses
        if int(item["id"]) != expense_id
    ]

    if len(updated_expenses) == len(expenses):
        print("Expense not found.")
        return

    save_expenses(updated_expenses)
    print("Expense deleted successfully!")


def main():
    initialize_file()

    while True:
        print("\n===== PYTRACK EXPENSE TRACKER =====")
        print("1. Add Expense")
        print("2. View Expenses")
        print("3. Expense Summary")
        print("4. Delete Expense")
        print("5. Exit")

        choice = input("\nChoose an option: ").strip()

        if choice == "1":
            add_expense()

        elif choice == "2":
            view_expenses()

        elif choice == "3":
            show_summary()

        elif choice == "4":
            delete_expense()

        elif choice == "5":
            print("Thank you for using PyTrack!")
            break

        else:
            print("Invalid choice. Try again.")


if __name__ == "__main__":
    main()
