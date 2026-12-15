import csv
import json
import os
from datetime import datetime

FILE_PATH = "expenses.json"
CSV_PATH = "expenses_export.csv"


def load_data():
    if not os.path.exists(FILE_PATH):
        return []
    try:
        with open(FILE_PATH, "r", encoding="utf-8") as f:
            data = json.load(f)
            return data if isinstance(data, list) else []
    except (json.JSONDecodeError, OSError):
        return []


def save_data(items):
    with open(FILE_PATH, "w", encoding="utf-8") as f:
        json.dump(items, f, indent=2)


def add_expense(expenses):
    raw_amount = input("Amount: ").strip()
    try:
        amount = float(raw_amount)
    except ValueError:
        print("Enter a valid number.")
        return

    if amount <= 0:
        print("Amount has to be positive.")
        return

    category = input("Category (Food, Transport, Bills...): ").strip().title()
    if not category:
        category = "Uncategorized"

    note = input("Description: ").strip()
    if not note:
        note = "No description"

    # Keep IDs simple based on current list length
    record = {
        "id": len(expenses) + 1,
        "date": datetime.now().strftime("%Y-%m-%d %H:%M"),
        "category": category,
        "amount": round(amount, 2),
        "description": note,
    }
    expenses.append(record)
    save_data(expenses)
    print("Saved.")


def show_expenses(expenses):
    if not expenses:
        print("\nNothing logged yet.")
        return

    print("\nID   | Date             | Category        | Amount    | Description")
    print("-" * 72)
    for e in expenses:
        amt_str = f"${e['amount']:.2f}"
        print(
            f"{e['id']:<4} | {e['date']:<16} | {e['category']:<15} | "
            f"{amt_str:<9} | {e['description']}"
        )


def show_summary(expenses):
    if not expenses:
        print("\nNo expenses to summarize.")
        return

    by_cat = {}
    total = 0.0
    for e in expenses:
        c = e["category"]
        by_cat[c] = by_cat.get(c, 0.0) + e["amount"]
        total += e["amount"]

    print("\nBy Category")
    print("-" * 32)
    for c, amt in by_cat.items():
        print(f"{c:<18} ${amt:.2f}")
    print("-" * 32)
    print(f"{'Total':<18} ${total:.2f}")


def export_csv(expenses):
    if not expenses:
        print("\nNothing to export.")
        return

    fields = ["id", "date", "category", "amount", "description"]
    with open(CSV_PATH, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=fields)
        writer.writeheader()
        for e in expenses:
            writer.writerow({k: e.get(k, "") for k in fields})

    print(f"Wrote {len(expenses)} rows to {CSV_PATH}.")


def run():
    expenses = load_data()

    while True:
        print("\n1) Add expense")
        print("2) List expenses")
        print("3) Category summary")
        print("4) Export CSV")
        print("5) Quit")

        opt = input("> ").strip()

        if opt == "1":
            add_expense(expenses)
        elif opt == "2":
            show_expenses(expenses)
        elif opt == "3":
            show_summary(expenses)
        elif opt == "4":
            export_csv(expenses)
        elif opt == "5":
            print("Bye.")
            break
        else:
            print("Pick 1 through 5.")


if __name__ == "__main__":
    run()
    
