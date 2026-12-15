# 💰 Personal Expense Tracker

\<p align="center">
&#x20; \<b>A Simple, Efficient & Python-Based Personal Finance Management Tool\</b>
\</p>

\<p align="center">
&#x20; \<img src="[https://img.shields.io/badge/Python-3.x-blue?logo=python&logoColor=white](https://img.shields.io/badge/Python-3.x-blue?logo=python\&logoColor=white)" />
&#x20; \<img src="[https://img.shields.io/badge/Storage-CSV-orange?logo=files&logoColor=white](https://img.shields.io/badge/Storage-CSV-orange?logo=files\&logoColor=white)" />
&#x20; \<img src="[https://img.shields.io/badge/Status-Completed-success](https://img.shields.io/badge/Status-Completed-success)" />
&#x20; \<img src="[https://img.shields.io/badge/License-MIT-green](https://img.shields.io/badge/License-MIT-green)" />
\</p>

---

## 📌 Overview

**Personal Expense Tracker** is a lightweight, command-line-based Python application designed to help users manage and monitor their daily expenses.

The application allows users to record expenses, organize spending by category, view transaction history, and generate overall and monthly spending summaries.

It uses CSV file storage to maintain expense records, making it simple, portable, and easy to use without requiring an external database.

## ✨ Features

- **➕ Add Expenses:** Record expenses with date, category, description, and amount.
- **📋 View Expenses:** Display all recorded transactions in an organized format.
- **📊 Category Summary:** Calculate total spending and analyze expenses by category.
- **📅 Monthly Summary:** View total expenses for a specific month.
- **💾 CSV Data Storage:** Automatically save expense records in a CSV file.
- **✅ Input Validation:** Validate dates and ensure expense amounts are positive.
- **🇮🇳 Indian Currency:** Display expenses using Indian Rupees (₹).
- **⚡ Lightweight:** Runs directly through the terminal without external dependencies.

## 🛠️ Technologies Used

| Technology      | Purpose                               |
| --------------- | ------------------------------------- |
| Python 3        | Core programming language             |
| CSV Module      | Expense data storage                  |
| Datetime Module | Date validation and monthly filtering |
| Pathlib Module  | File and directory handling           |

## 📂 Project Structure

```text
Personal-Expense-Tracker/
│
├── expense_tracker.py    # Main application
├── expenses.csv          # Expense records (created automatically)
└── README.md             # Project documentation
```

## ⚙️ Installation & Setup

### 1. Clone the Repository

```bash
git clone https://github.com/your-username/Personal-Expense-Tracker.git
```

### 2. Navigate to the Project Directory

```bash
cd Personal-Expense-Tracker
```

### 3. Run the Application

```bash
python expense_tracker.py
```

**Requirements:** Python 3.x installed on your system.

No additional Python packages are required.

## 🚀 How to Use

After running the application, the following menu appears:

```text
===== PERSONAL EXPENSE TRACKER =====

1. Add expense
2. View expenses
3. Overall category summary
4. Monthly summary
5. Exit

Choose an option:
```

### 1. Add Expense

Enter the expense details:

```text
Date (YYYY-MM-DD, blank for today): 2026-12-15
Amount: ₹500
Category (Food/Travel/Bills/Shopping/Other): Food
Description: Lunch

Expense saved.
```

### 2. View Expenses

Displays all recorded transactions:

```text
DATE       | CATEGORY   | DESCRIPTION              | AMOUNT
------------------------------------------------------------------------
2026-12-15 | Food       | Lunch                    | ₹500.00
2026-12-15 | Travel     | Bus Ticket               | ₹100.00
```

### 3. Overall Category Summary

Displays total spending and category-wise expenses:

```text
Total spending: ₹600.00

Spending by category:
  Food            ₹500.00
  Travel          ₹100.00
```

### 4. Monthly Summary

Enter a month in `YYYY-MM` format:

```text
Enter month (YYYY-MM): 2026-12

Total spending in 2026-12: ₹600.00
```

## 📁 Data Storage

All expense records are stored locally in `expenses.csv`.

**CSV Structure:**

| Date       | Category | Description | Amount |
| ---------- | -------- | ----------- | ------ |
| 2026-12-15 | Food     | Lunch       | 500.00 |
| 2026-12-15 | Travel   | Bus Ticket  | 100.00 |

The CSV file is automatically created when the first expense is recorded.

## 🧠 Core Concepts Implemented

This project demonstrates practical Python programming concepts:

- Functions and modular programming
- Conditional statements and loops
- Lists and dictionaries
- File handling and CSV operations
- Exception handling using `try-except`
- Date and time manipulation
- Data filtering and aggregation
- Input validation

## 🔮 Future Enhancements

The project can be extended with additional features:

- [ ] Graphical User Interface (GUI) using Tkinter.
- [ ] Expense visualization using Matplotlib.
- [ ] Budget setting and spending alerts.
- [ ] Interactive dashboard for financial analysis.
- [ ] Search and filter expenses by category or date.
- [ ] Edit and delete existing transactions.
- [ ] Export monthly reports to PDF or Excel.
- [ ] Database integration using MySQL or SQLite.

## 🎯 Project Objective

The primary objective of this project is to develop a simple personal finance management application while applying fundamental Python programming concepts to solve a real-world problem.

It also demonstrates how file handling, data processing, and input validation can be combined to build a practical software application.

## 👨‍💻 Author

**Kapil Ugale**

Computer Engineering Student | Python Developer | Software Development Enthusiast

\<p align="left">
&#x20; \<a href="[https://github.com/KapilUgale](https://github.com/KapilUgale)">
&#x20;   \<img src="[https://img.shields.io/badge/GitHub-KapilUgale-181717?style=for-the-badge&logo=github](https://img.shields.io/badge/GitHub-KapilUgale-181717?style=for-the-badge\&logo=github)" />
&#x20; \</a>
\</p>


---

\<p align="center">
&#x20; ⭐ If you find this project useful, consider giving it a star!
&#x20; \<br/>
&#x20; \<b>Built with ❤️ using Python\</b>
\</p>
