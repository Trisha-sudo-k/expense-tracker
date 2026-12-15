import csv
import json
import os
from datetime import datetime

DATA_FILE = "expenses.json"


def load_expenses():
    if not os.path.exists(DATA_FILE):
        return []
    with open(DATA_FILE, "r", encoding="utf-8") as file:
        try:
            return json.load(file)
        except json.JSONDecodeError:
            return []


def save_expenses(expenses):
    with open(DATA_FILE, "w", encoding="utf-8") as file:
        json.dump(expenses, file, indent=4)


def add_expense(expenses):
    try:
        amount = float(input("Enter amount: "))
        if amount <= 0:
            print("Amount must be greater than zero.")
            return
    except ValueError:
        print("Invalid amount. Please enter a numeric value.")
        return

    category = (
        input("Enter category (e.g., Food, Transport, Bills): ").strip().title()
    )
    description = input("Enter description: ").strip()
    date = datetime.now().strftime("%Y-%m-%d %H:%M")

    expense = {
        "id": len(expenses) + 1,
        "date": date,
        "category": category or "Uncategorized",
        "description": description or "No description",
        "amount": round(amount, 2),
    }

    expenses.append(expense)
    save_expenses(expenses)
    print("Expense added successfully!")


def view_expenses(expenses):
    if not expenses:
        print("\nNo expenses recorded yet.")
        return

    print(
        f"\n{'ID':<4} | {'Date':<16} | {'Category':<15} | {'Amount':<10} | {'Description'}"
    )
    print("-" * 70)
    for item in expenses:
        print(
            f"{item['id']:<4} | {item['date']:<16} | {item['category']:<15} | "
            f"${item['amount']:<9.2f} | {item['description']}"
        )


def summary_by_category(expenses):
    if not expenses:
        print("\nNo expenses to summarize.")
        return

    totals = {}
    grand_total = 0.0
    for item in expenses:
        cat = item["category"]
        totals[cat] = totals.get(cat, 0.0) + item["amount"]
        grand_total += item["amount"]

    print("\n--- Expense Summary by Category ---")
    for cat, total in totals.items():
        print(f"{cat:<15}: ${total:.2f}")
    print("-" * 35)
    print(f"{'Total':<15}: ${grand_total:.2f}")


def export_to_csv(expenses):
    if not expenses:
        print("\nNo expenses to export.")
        return

    filename = "expenses_export.csv"
    with open(filename, "w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(
            file, fieldnames=["id", "date", "category", "amount", "description"]
        )
        writer.writeheader()
        writer.writerows(expenses)
    print(f"Exported {len(expenses)} records to {filename}.")


def main():
    expenses = load_expenses()
    while True:
        print("\n=== Personal Expense Tracker ===")
        print("1. Add Expense")
        print("2. View All Expenses")
        print("3. View Summary by Category")
        print("4. Export to CSV")
        print("5. Exit")

        choice = input("Choose an option (1-5): ").strip()

        if choice == "1":
            add_expense(expenses)
        elif choice == "2":
            view_expenses(expenses)
        elif choice == "3":
            summary_by_category(expenses)
        elif choice == "4":
            export_to_csv(expenses)
        elif choice == "5":
            print("Goodbye!")
            break
        else:
            print("Invalid choice. Please select 1-5.")


if __name__ == "__main__":
    main()
          
