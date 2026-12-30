# Personal Finance Tracker

A beginner Python project for recording and reviewing personal income and expenses. This repository contains two implementations of the same application: a procedural version and an object-oriented version.

## Project versions

### Version 1.0 — Procedural Programming
The first version uses functions and a list of dictionaries to store transactions.

Features:
- Add income and expense transactions
- View all transactions
- Search for a transaction by title
- Delete a transaction by title
- Calculate total income, expenses, and balance
- View an expense report grouped by category
- Add multiple transactions before returning to the main menu

### Version 2.0 — Object-Oriented Programming
The second version redesigns the project using classes and objects.

Main classes:
- `Transaction`: stores shared transaction information and validates positive amounts.
- `Income`: inherits from `Transaction` and represents income.
- `Expense`: inherits from `Transaction` and overrides `signed_amount()` to return a negative amount.
- `FinanceTracker`: manages transactions and generates reports.

OOP concepts demonstrated:
- Classes and objects
- Constructors (`__init__`)
- Inheritance
- `super()`
- Method overriding
- Polymorphism
- `__str__`

## Repository structure

```text
Personal-Finance-Tracker/
├── procedural-version/
│   └── main.py
├── oop-version/
│   └── main.py
├── README.md
└── .gitignore
```

## Requirements

- Python 3.9 or later
- No third-party packages are required

## How to run

```bash
python procedural-version/main.py
python oop-version/main.py
```

Depending on your system, use `python3` instead of `python`.

## Notes and current limitations

- Transaction data is stored in memory and is cleared when the program exits. File or database persistence is not implemented yet.
- Searching and deleting are based on transaction titles. If titles are duplicated, search displays all matching transactions, while delete removes the first matching transaction.
- The category report in version 1.0 totals expenses by category. The category report in version 2.0 totals all transactions matching the selected category, including income and expenses.
- Currency is not specified; amounts are entered as plain numbers.

## Learning progression

Version 1.0 was built with procedural programming. Version 2.0 revisits the same problem with object-oriented programming. Keeping both versions makes the learning progression visible and provides a comparison of two approaches to organizing a Python program.

## Author

Created as a Python learning project by [RadanRahimzadeh](https://github.com/RadanRahimzadeh).
