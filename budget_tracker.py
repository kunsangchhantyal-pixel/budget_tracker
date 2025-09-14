#budget tracker

transactions = []

def add_transaction():
    t_type = input("Enter type (income/expense): ").lower()
    amount = float(input("Enter amount: "))
    desc = input("Enter description: ")
    transactions.append({"type": t_type, "amount": amount, "description": desc})
    print("Transaction added!\n")

def view_transaction():
    if not transactions:
        print("No transactions yet.\n")
    else:
        for i, t in enumerate(transactions, 1):
            print(f"{i}. {t['type']} - {t['amount']} - {t['description']}")
    print()

def summary():
    income = sum(t['amount'] for t in transactions if t['type'] == "income")
    expense = sum(t['amount'] for t in transactions if t['type'] == "expense")
    balance = income - expense
    print(f"Total Income: {income}")
    print(f"Total Expense: {expense}")
    print(f"Balance: {balance}")

while True:
    print("1. Add Transaction")
    print("2. View Transaction")
    print("3. Summary")
    print("4. Exit")
    choice = input("Chose an option: ")

    if choice == "1":
        add_transaction()
    elif choice == "2":
        view_transaction()
    elif choice == "3":
        summary()
    elif choice == "4":
        print("Goodbye!")
        break
    else:
        print("Invalid choice, try again.\n")

