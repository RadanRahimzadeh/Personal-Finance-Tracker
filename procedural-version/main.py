transactions = []


def add_transaction(transactions: list[dict]):
    transaction_title = input("Enter Transaction Title: ").strip()

    if not transaction_title:
        print("Transaction title cannot be empty!")
        return

    while True:
        amount_text = input("Enter Transaction Amount: ")

        try:
            transaction_amount = float(amount_text)
        except ValueError:
            print("Please enter a valid number!")
            continue

        if transaction_amount <= 0:
            print("Amount must be greater than zero!")
            continue

        break

    while True:
        transaction_type = input(
            "Enter Transaction Type (income/expense): "
        ).strip().lower()

        if transaction_type in ("income", "expense"):
            break

        print("Invalid transaction type! Please enter income or expense.")

    transaction_category = input("Enter Transaction Category: ").strip()

    if not transaction_category:
        print("Category cannot be empty!")
        return

    transaction = {
        "title": transaction_title,
        "amount": transaction_amount,
        "type": transaction_type,
        "category": transaction_category
    }

    transactions.append(transaction)
    print(f"{transaction_title} added successfully!")


def view_transactions(transactions: list[dict]):
    if not transactions:
        print("No transactions found!")
        return

    for transaction in transactions:
        print(
            f"Title: {transaction['title']} | "
            f"Amount: {transaction['amount']:.2f} | "
            f"Type: {transaction['type']} | "
            f"Category: {transaction['category']}"
        )


def search_transaction(transactions: list[dict]):
    search_title = input("Enter transaction title: ").strip()
    found = False

    for transaction in transactions:
        if transaction["title"].lower() == search_title.lower():
            print(transaction)
            found = True

    if not found:
        print("Transaction not found!")


def delete_transaction(transactions: list[dict]):
    delete_title = input("Enter transaction title to delete: ").strip()
    found = False

    for transaction in transactions:
        if transaction["title"].lower() == delete_title.lower():
            transactions.remove(transaction)
            print("Transaction deleted successfully!")
            found = True
            break

    if not found:
        print("Transaction not found!")


def view_balance(transactions: list[dict]):
    total_income = 0
    total_expenses = 0

    for transaction in transactions:
        if transaction["type"] == "income":
            total_income += transaction["amount"]
        elif transaction["type"] == "expense":
            total_expenses += transaction["amount"]

    balance = total_income - total_expenses

    print(f"Total Income: {total_income:.2f}")
    print(f"Total Expenses: {total_expenses:.2f}")
    print(f"Balance: {balance:.2f}")


def financial_report(transactions: list[dict]):
    income_count = 0
    expense_count = 0
    total_income = 0
    total_expenses = 0

    for transaction in transactions:
        if transaction["type"] == "income":
            income_count += 1
            total_income += transaction["amount"]
        elif transaction["type"] == "expense":
            expense_count += 1
            total_expenses += transaction["amount"]

    balance = total_income - total_expenses

    print("========== Financial Report ==========")
    print(f"Total Transactions: {len(transactions)}")
    print(f"Income Transactions: {income_count}")
    print(f"Expense Transactions: {expense_count}")
    print(f"Total Income: {total_income:.2f}")
    print(f"Total Expenses: {total_expenses:.2f}")
    print(f"Final Balance: {balance:.2f}")


def category_report(transactions: list[dict]):
    expenses = {}

    for transaction in transactions:
        if transaction["type"] == "expense":
            category = transaction["category"]
            amount = transaction["amount"]

            if category in expenses:
                expenses[category] += amount
            else:
                expenses[category] = amount

    print("========== Expense Report by Category ==========")

    if not expenses:
        print("No expenses found!")
        return

    for category, amount in expenses.items():
        print(f"{category}: {amount:.2f}")


while True:
    print("\n========== Personal Finance Tracker 1.0 ==========")
    print("1. Add Transaction")
    print("2. View All Transactions")
    print("3. Search Transaction")
    print("4. Delete Transaction")
    print("5. View Balance")
    print("6. Financial Report")
    print("7. Category Report")
    print("8. Exit")

    choice = input("Enter your choice: ").strip()

    if choice == "1":
        while True:
            print("\n========== Add Transaction ==========")
            print("1. Add Transaction")
            print("2. Back to Main Menu")

            submenu_choice = input("Enter your choice: ").strip()

            if submenu_choice == "1":
                add_transaction(transactions)
            elif submenu_choice == "2":
                break
            else:
                print("Invalid choice!")

    elif choice == "2":
        view_transactions(transactions)
    elif choice == "3":
        search_transaction(transactions)
    elif choice == "4":
        delete_transaction(transactions)
    elif choice == "5":
        view_balance(transactions)
    elif choice == "6":
        financial_report(transactions)
    elif choice == "7":
        category_report(transactions)
    elif choice == "8":
        print("Thank you for using Personal Finance Tracker!")
        break
    else:
        print("Invalid choice!")
