import csv
from datetime import datetime
from pathlib import Path

DATA_FILE = Path("expenses.csv")
FIELDS = ["date", "category", "description", "amount"]

def load_expenses():
    if not DATA_FILE.exists():
        return []
    with DATA_FILE.open("r", newline="", encoding="utf-8") as file:
        return list(csv.DictReader(file))

def save_expense(expense):
    file_exists = DATA_FILE.exists()
    with DATA_FILE.open("a", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=FIELDS)
        if not file_exists:
            writer.writeheader()
        writer.writerow(expense)

def add_expense():
    date = input("Date (YYYY-MM-DD, blank for today): ").strip()
    if not date:
        date = datetime.today().strftime("%Y-%m-%d")
    try:
        datetime.strptime(date, "%Y-%m-%d")
        amount = float(input("Amount: ₹"))
        if amount <= 0:
            raise ValueError
    except ValueError:
        print("Please enter a valid date and a positive amount.")
        return

    category = input("Category (Food/Travel/Bills/Shopping/Other): ").strip().title()
    description = input("Description: ").strip()
    save_expense({
        "date": date,
        "category": category or "Other",
        "description": description,
        "amount": f"{amount:.2f}"
    })
    print("Expense saved.")

def view_expenses(expenses):
    if not expenses:
        print("No expenses recorded yet.")
        return
    print("\nDATE       | CATEGORY   | DESCRIPTION              | AMOUNT")
    print("-" * 72)
    for item in expenses:
        print(f'{item["date"]} | {item["category"]:<10} | '
              f'{item["description"][:24]:<24} | ₹{float(item["amount"]):.2f}')

def show_summary(expenses):
    if not expenses:
        print("No data available for summary.")
        return
    total = sum(float(e["amount"]) for e in expenses)
    print(f"\nTotal spending: ₹{total:.2f}")

    totals = {}
    for item in expenses:
        category = item["category"]
        totals[category] = totals.get(category, 0) + float(item["amount"])

    print("Spending by category:")
    for category, amount in sorted(totals.items(), key=lambda x: x[1], reverse=True):
        print(f"  {category:<15} ₹{amount:.2f}")

def monthly_summary(expenses):
    month = input("Enter month (YYYY-MM): ").strip()
    try:
        datetime.strptime(month, "%Y-%m")
    except ValueError:
        print("Use YYYY-MM format, for example 2026-12.")
        return
    selected = [e for e in expenses if e["date"].startswith(month)]
    if not selected:
        print("No expenses found for that month.")
        return
    total = sum(float(e["amount"]) for e in selected)
    print(f"Total spending in {month}: ₹{total:.2f}")

def main():
    while True:
        print("\n===== PERSONAL EXPENSE TRACKER =====")
        print("1. Add expense")
        print("2. View expenses")
        print("3. Overall category summary")
        print("4. Monthly summary")
        print("5. Exit")
        choice = input("Choose an option: ").strip()

        if choice == "1":
            add_expense()
        elif choice == "2":
            view_expenses(load_expenses())
        elif choice == "3":
            show_summary(load_expenses())
        elif choice == "4":
            monthly_summary(load_expenses())
        elif choice == "5":
            print("Thank you for using Expense Tracker.")
            break
        else:
            print("Invalid choice. Select 1-5.")

if __name__ == "__main__":
    main()
