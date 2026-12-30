# Personal Finance Tracker

A beginner Python project for managing personal income and expenses through a simple command-line menu.

This repository contains two versions of the same project. Version 1.0 was written with functions, lists, and dictionaries. Version 2.0 is a rewrite using classes and object-oriented programming.

## Project versions

### Version 1.0 — Procedural Programming

The first version organizes the program with functions and stores transactions as dictionaries inside a list.

Features:
- Add income and expense transactions
- View all saved transactions during the current run
- Search for a transaction by title
- Delete a transaction by title
- Calculate total income, total expenses, and balance
- Show an expense report grouped by category
- Add more than one transaction before returning to the main menu

### Version 2.0 — Object-Oriented Programming

The second version keeps the main features and organizes the program with classes and objects.

Classes:
- `Transaction`: stores the shared information for a transaction and checks that the amount is greater than zero.
- `Income`: inherits from `Transaction` and represents income.
- `Expense`: inherits from `Transaction` and overrides `signed_amount()` so expenses reduce the balance.
- `FinanceTracker`: stores and manages the transaction objects.

OOP concepts used:
- Classes and objects
- `__init__` (constructor)
- Instance attributes and methods
- Inheritance
- `super()`
- Method overriding
- Polymorphism
- `__str__`

## Folder structure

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

- Python 3.9 or newer
- No external libraries are needed

## Run the project

From the repository folder, run the version you want:

**Procedural version**

```bash
python procedural-version/main.py
```

**OOP version**

```bash
python oop-version/main.py
```

If your computer uses the `python3` command, replace `python` with `python3`.

## Example manual test

You can try these transactions to check the balance calculation:

| Transaction | Type | Amount |
|---|---|---:|
| Salary | Income | 3000 |
| Grocery | Expense | 200 |
| Internet | Expense | 50 |

Expected balance: **2750**

Then try viewing the transactions, searching for Grocery, opening the reports, deleting Grocery, and checking the balance again. The expected balance after deleting Grocery is **2950**.

## Current limitations

This is a learning project and is not intended to be a complete finance application.

- Transactions are kept in memory. They are lost when the program exits because file storage has not been added yet.
- Amount input uses `float()`. Entering non-numeric text can stop the program with an error.
- Search and delete use transaction titles. If titles are duplicated, search displays all matching transactions, while delete removes the first matching transaction.
- The category report in version 1.0 groups expenses by category. The category report in version 2.0 totals the amounts of all transactions in the selected category, including income and expenses.
- No currency is selected; amounts are entered as plain numbers.

## What I learned from this project

I first built the project using procedural programming. After learning the basics of object-oriented programming, I rewrote it using classes, inheritance, method overriding, and polymorphism.

The two versions are kept together to show my learning progress and how the same small program can be organized in different ways.

## Author

[RadanRahimzadeh](https://github.com/RadanRahimzadeh)
