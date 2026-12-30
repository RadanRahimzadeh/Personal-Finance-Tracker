class Transaction:
    def __init__(self, title, amount, transaction_type, category):
        if amount <= 0:
            raise ValueError("Amount must be greater than zero!")

        self.title = title
        self.amount = amount
        self.type = transaction_type
        self.category = category

    def __str__(self):
        return (
            f"Title: {self.title} | "
            f"Amount: {self.amount:.2f} | "
            f"Type: {self.type} | "
            f"Category: {self.category}"
        )

    def signed_amount(self):
        return self.amount


class Income(Transaction):
    def __init__(self, title, amount, category):
        super().__init__(title, amount, "income", category)


class Expense(Transaction):
    def __init__(self, title, amount, category):
        super().__init__(title, amount, "expense", category)

    def signed_amount(self):
        return -self.amount


class FinanceTracker:
    def __init__(self):
        self.transactions = []

    def add_transaction(self, transaction):
        self.transactions.append(transaction)

    def view_transactions(self):
        if not self.transactions:
            print("No transactions found!")
            return

        for transaction in self.transactions:
            print(transaction)

    def calculate_balance(self):
        balance = 0

        for transaction in self.transactions:
            balance += transaction.signed_amount()

        return balance

    def search_transaction(self, title):
        found = False

        for transaction in self.transactions:
            if transaction.title.lower() == title.lower():
                print(transaction)
                found = True

        if not found:
            print("Transaction not found!")

    def delete_transaction(self, title):
        for transaction in self.transactions:
            if transaction.title.lower() == title.lower():
                self.transactions.remove(transaction)
                print("Transaction deleted successfully!")
                return

        print("Transaction not found!")

    def financial_report(self):
        total_income = 0
        total_expenses = 0

        for transaction in self.transactions:
            if transaction.type == "income":
                total_income += transaction.amount
            elif transaction.type == "expense":
                total_expenses += transaction.amount

        total_balance = self.calculate_balance()

        return (
            "\n========== Financial Report ==========\n"
            f"Total Transactions: {len(self.transactions)}\n"
            f"Total Income: {total_income:.2f}\n"
            f"Total Expenses: {total_expenses:.2f}\n"
            f"Total Balance: {total_balance:.2f}"
        )

    def category_report(self, category):
        category_total = 0
        found = False

        for transaction in self.transactions:
            if transaction.category.lower() == category.lower():
                category_total += transaction.amount
                found = True

        if not found:
            return f"No transactions found in category: {category}"

        return (
            f"\nCategory: {category}\n"
            f"Total Amount: {category_total:.2f}"
        )


def get_valid_amount():
    while True:
        amount_text = input("Enter amount: ")

        try:
            amount = float(amount_text)
        except ValueError:
            print("Please enter a valid number!")
            continue

        if amount <= 0:
            print("Amount must be greater than zero!")
            continue

        return amount


tracker = FinanceTracker()

while True:
    print("\n========== Personal Finance Tracker 2.0 ==========")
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
            title = input(
                "Enter transaction title (or 'stop' to return): "
            ).strip()

            if title.lower() == "stop":
                break

            if not title:
                print("Transaction title cannot be empty!")
                continue

            amount = get_valid_amount()
            category = input("Enter category: ").strip()

            if not category:
                print("Category cannot be empty!")
                continue

            transaction_type = input(
                "Enter transaction type (income/expense): "
            ).strip().lower()

            if transaction_type == "income":
                transaction = Income(title, amount, category)
                tracker.add_transaction(transaction)
                print("Income added successfully!")
            elif transaction_type == "expense":
                transaction = Expense(title, amount, category)
                tracker.add_transaction(transaction)
                print("Expense added successfully!")
            else:
                print("Invalid transaction type!")

    elif choice == "2":
        tracker.view_transactions()
    elif choice == "3":
        title = input("Enter transaction title to search: ").strip()
        tracker.search_transaction(title)
    elif choice == "4":
        title = input("Enter transaction title to delete: ").strip()
        tracker.delete_transaction(title)
    elif choice == "5":
        print(f"Current Balance: {tracker.calculate_balance():.2f}")
    elif choice == "6":
        print(tracker.financial_report())
    elif choice == "7":
        category = input("Enter transaction category to search: ").strip()
        print(tracker.category_report(category))
    elif choice == "8":
        print("Thank you for using Personal Finance Tracker!")
        break
    else:
        print("Invalid choice!")
