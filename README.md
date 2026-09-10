<img width="860" height="601" alt="image" src="https://github.com/user-attachments/assets/9c2517e4-21f9-40b3-8c60-990ae10d755b" />


# 💰 Smart Expense Tracker

A Python-based command-line application for managing and analyzing personal expenses. The application allows users to create accounts, log in, record daily expenses, view expense history, and generate monthly and category-wise spending summaries.

## ✨ Features

* 🔐 **User Authentication**

  * Register a new account
  * Login using existing credentials

* ➕ **Add Expenses**

  * Record the date of an expense
  * Specify expense category
  * Enter the amount
  * Add a description

* 📋 **View Expenses**

  * View previously recorded expenses
  * Keep track of daily spending

* 📅 **Monthly Summary**

  * Calculate total expenses for a month
  * Review monthly spending patterns

* 📊 **Category Breakdown**

  * Analyze expenses based on categories
  * Understand where money is being spent

* 💾 **CSV Data Storage**

  * User information is stored in `users.csv`
  * Expense information is stored in `expences.csv`

* ⚡ **Simple CLI Interface**

  * Menu-driven command-line interaction
  * Lightweight and easy to run

## 🛠️ Tech Stack

| Technology             | Purpose                                   |
| ---------------------- | ----------------------------------------- |
| Python                 | Application logic                         |
| CSV                    | Data storage                              |
| File Handling          | Reading and writing user and expense data |
| Command Line Interface | User interaction                          |

## 📂 Project Structure

```text
Smart_Expense_Tracker/
│
├── main.py
├── expences.csv
├── users.csv
└── README.md
```

### File Description

* `main.py` — Contains the main application logic and CLI menus.
* `expences.csv` — Stores recorded expense information.
* `users.csv` — Stores registered user information.
* `README.md` — Project documentation.

## 🚀 Getting Started

### Prerequisites

Make sure Python 3.x is installed on your system.

Check your Python installation:

```bash
python --version
```

### Installation

Clone the repository:

```bash
git clone https://github.com/abhinav2-005/Smart_Expense_Tracker.git
```

Navigate to the project directory:

```bash
cd Smart_Expense_Tracker
```

### Run the Application

```bash
python main.py
```

## 🔄 Application Flow

```text
Start
  │
  ▼
Login / Register
  │
  ▼
Expense Tracker Menu
  │
  ├── Add Expense
  │
  ├── View Expenses
  │
  ├── Monthly Summary
  │
  ├── Category Breakdown
  │
  └── Exit
```

## 🧾 Example

When adding an expense, the application accepts information such as:

```text
Enter Date (YYYY-MM-DD): 2026-04-23
Enter Category: Clothes
Enter amount: 1000
Enter Description: Summer wear

Expenses added
```

## 📚 Concepts Used

This project demonstrates several Python programming concepts:

* Variables and data types
* Functions
* Conditional statements
* Loops
* User input
* File handling
* CSV data processing
* String manipulation
* Basic data analysis
* Command-line application design

## 🎯 Project Objective

The main objective of this project is to provide a simple way to record and analyze personal expenses while practicing Python programming, file handling, and basic data processing.

## 🔮 Future Improvements

Some features that could be added in future versions:

* 📈 Graphical expense charts
* ✏️ Edit existing expenses
* 🗑️ Delete expenses
* 🔎 Search and filter expenses
* 📊 Weekly and yearly reports
* 💰 Budget tracking
* 📤 Export reports
* 🗄️ Migration from CSV to a database such as MySQL or SQLite
* 🖥️ GUI or web-based interface

## 👨‍💻 Author

**Abhinav Raavi**

GitHub: [abhinav2-005](https://github.com/abhinav2-005)

---

⭐ If you find this project useful, consider giving the repository a star!
