
import csv
from datetime import datetime
from pathlib import Path
from colorama import Fore, Style, init

# Initialize colors
init(autoreset=True)

# Configuration
DATA_FILE = Path("expenses.csv")
FIELDS = ["date", "category", "description", "amount"]

# Colors
GREEN = Fore.GREEN
RED = Fore.RED
CYAN = Fore.CYAN
YELLOW = Fore.YELLOW
MAGENTA = Fore.MAGENTA
WHITE = Fore.WHITE
RESET = Style.RESET_ALL


# ---------------- HEADER ----------------

def header():
    print(CYAN + """
╔══════════════════════════════════════════╗
║                                          ║
║        💰 PERSONAL EXPENSE TRACKER       ║
║                                          ║
║          Manage Money Smartly!           ║
║                                          ║
╚══════════════════════════════════════════╝
""" + RESET)


# ---------------- UTILITIES ----------------

def line():
    print(CYAN + "─" * 70 + RESET)


def money(amount):
    return f"₹{amount:,.2f}"


# ---------------- LOAD EXPENSES ----------------

def load_expenses():
    if not DATA_FILE.exists():
        return []

    try:
        with DATA_FILE.open("r", newline="", encoding="utf-8") as file:
            return list(csv.DictReader(file))
    except (OSError, csv.Error):
        print(RED + "Error reading expense file!")
        return []


# ---------------- SAVE EXPENSE ----------------

def save_expense(expense):
    file_exists = DATA_FILE.exists()

    with DATA_FILE.open("a", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=FIELDS)

        if not file_exists or DATA_FILE.stat().st_size == 0:
            writer.writeheader()

        writer.writerow(expense)


# ---------------- ADD EXPENSE ----------------

def add_expense():
    print(MAGENTA + "\n➕ ADD NEW EXPENSE")
    line()

    date = input("📅 Date (YYYY-MM-DD, blank for today): ").strip()

    if not date:
        date = datetime.today().strftime("%Y-%m-%d")

    try:
        datetime.strptime(date, "%Y-%m-%d")

        amount = float(input("💵 Amount (₹): "))

        if amount <= 0:
            raise ValueError

    except ValueError:
        print(RED + "\n❌ Invalid date or amount!")
        return

    print(YELLOW + """
Categories:
1. Food
2. Travel
3. Bills
4. Shopping
5. Education
6. Entertainment
7. Other
""")

    categories = {
        "1": "Food",
        "2": "Travel",
        "3": "Bills",
        "4": "Shopping",
        "5": "Education",
        "6": "Entertainment",
        "7": "Other"
    }

    choice = input("Select category (1-7): ").strip()
    category = categories.get(choice, "Other")

    description = input("📝 Description: ").strip()

    expense = {
        "date": date,
        "category": category,
        "description": description or "No description",
        "amount": f"{amount:.2f}"
    }

    try:
        save_expense(expense)
        print(GREEN + "\n✅ Expense added successfully!")
        print(f"   Category : {category}")
        print(f"   Amount   : {money(amount)}")
    except OSError:
        print(RED + "\n❌ Unable to save expense.")


# ---------------- VIEW EXPENSES ----------------

def view_expenses(expenses):
    print(MAGENTA + "\n📋 ALL EXPENSES")
    line()

    if not expenses:
        print(YELLOW + "No expenses recorded yet.")
        return

    print(
        f"{'NO.':<5}{'DATE':<13}{'CATEGORY':<17}"
        f"{'DESCRIPTION':<23}{'AMOUNT':>12}"
    )
    line()

    for i, item in enumerate(expenses, 1):
        try:
            print(
                f"{i:<5}"
                f"{item['date']:<13}"
                f"{item['category']:<17}"
                f"{item['description'][:20]:<23}"
                f"{money(float(item['amount'])):>12}"
            )
        except (KeyError, ValueError):
            print(RED + f"Invalid record at row {i}")

    line()

    total = sum(float(e["amount"]) for e in expenses)
    print(GREEN + f"TOTAL SPENDING: {money(total)}")


# ---------------- CATEGORY SUMMARY ----------------

def show_summary(expenses):
    print(MAGENTA + "\n📊 SPENDING SUMMARY")
    line()

    if not expenses:
        print(YELLOW + "No data available.")
        return

    total = sum(float(e["amount"]) for e in expenses)

    print(WHITE + f"\n💰 Total Expenses : {money(total)}")
    print(WHITE + f"📦 Total Records  : {len(expenses)}")

    totals = {}

    for item in expenses:
        category = item["category"]
        totals[category] = totals.get(category, 0) + float(item["amount"])

    print(CYAN + "\n📈 CATEGORY-WISE BREAKDOWN")
    line()

    for category, amount in sorted(
        totals.items(), key=lambda x: x[1], reverse=True
    ):
        percentage = (amount / total) * 100
        bar = "█" * int(percentage / 5)

        print(f"{category:<16} {money(amount):>12}")
        print(GREEN + f"   {bar:<20} {percentage:.1f}%")

    line()


# ---------------- MONTHLY SUMMARY ----------------

def monthly_summary(expenses):
    print(MAGENTA + "\n📅 MONTHLY REPORT")
    line()

    month = input("Enter month (YYYY-MM): ").strip()

    try:
        datetime.strptime(month, "%Y-%m")
    except ValueError:
        print(RED + "Invalid format! Use YYYY-MM.")
        return

    selected = [e for e in expenses if e["date"].startswith(month)]

    if not selected:
        print(YELLOW + "No expenses found for this month.")
        return

    total = sum(float(e["amount"]) for e in selected)

    print(CYAN + f"\nReport for: {month}")
    print(WHITE + f"Total Expenses : {money(total)}")
    print(WHITE + f"Transactions  : {len(selected)}")

    totals = {}

    for item in selected:
        category = item["category"]
        totals[category] = totals.get(category, 0) + float(item["amount"])

    print("\nCategory Breakdown:")

    for category, amount in sorted(
        totals.items(), key=lambda x: x[1], reverse=True
    ):
        print(f"  {category:<18} {money(amount)}")


# ---------------- SEARCH EXPENSE ----------------

def search_expense(expenses):
    print(MAGENTA + "\n🔍 SEARCH EXPENSE")
    line()

    keyword = input("Enter category or description: ").strip().lower()

    results = [
        e for e in expenses
        if keyword in e["category"].lower()
        or keyword in e["description"].lower()
    ]

    if not results:
        print(YELLOW + "No matching expenses found.")
        return

    view_expenses(results)


# ---------------- DELETE EXPENSE ----------------

def delete_expense():
    expenses = load_expenses()

    print(MAGENTA + "\n🗑️ DELETE EXPENSE")
    line()

    if not expenses:
        print(YELLOW + "No expenses available.")
        return

    view_expenses(expenses)

    try:
        number = int(input("\nEnter expense number to delete: "))

        if number < 1 or number > len(expenses):
            raise ValueError

        confirm = input("Are you sure? (y/n): ").lower()

        if confirm != "y":
            print(YELLOW + "Deletion cancelled.")
            return

        deleted = expenses.pop(number - 1)

        with DATA_FILE.open("w", newline="", encoding="utf-8") as file:
            writer = csv.DictWriter(file, fieldnames=FIELDS)
            writer.writeheader()
            writer.writerows(expenses)

        print(GREEN + f"\n✅ Deleted: {deleted['description']}")

    except ValueError:
        print(RED + "Invalid expense number!")
    except OSError:
        print(RED + "Unable to update expense file!")


# ---------------- MAIN MENU ----------------

def main():
    while True:
        header()

        print(YELLOW + "              MAIN MENU")
        line()

        print("  1. ➕ Add New Expense")
        print("  2. 📋 View All Expenses")
        print("  3. 📊 Overall Summary")
        print("  4. 📅 Monthly Report")
        print("  5. 🔍 Search Expense")
        print("  6. 🗑️ Delete Expense")
        print("  7. 🚪 Exit")

        line()

        choice = input(CYAN + "\nSelect Option (1-7): ").strip()

        if choice == "1":
            add_expense()

        elif choice == "2":
            view_expenses(load_expenses())

        elif choice == "3":
            show_summary(load_expenses())

        elif choice == "4":
            monthly_summary(load_expenses())

        elif choice == "5":
            search_expense(load_expenses())

        elif choice == "6":
            delete_expense()

        elif choice == "7":
            print(GREEN + """
╔══════════════════════════════════════════╗
║       Thank You for Using Tracker!       ║
║            Happy Saving! 💰              ║
╚══════════════════════════════════════════╝
""")
            break

        else:
            print(RED + "\n❌ Invalid choice! Select 1-7.")

        input(YELLOW + "\nPress Enter to continue...")


# ---------------- RUN APPLICATION ----------------

if __name__ == "__main__":
    main()
