import json
import os

FILE = "expenses.json"

# Load saved expenses
if os.path.exists(FILE):
    with open(FILE, "r") as f:
        expenses = json.load(f)
else:
    expenses = []

print("STUDENT EXPENSE TRACKER")

while True:
    print("\n1. Add Expense")
    print("2. View Expenses")
    print("3. Total Expenses")
    print("4. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        name = input("Expense name: ")
        amount = float(input("Amount: "))
        category = input("Category: ")

        expenses.append({
            "name": name,
            "amount": amount,
            "category": category
        })

        with open(FILE, "w") as f:
            json.dump(expenses, f, indent=4)

        print("Expense saved!")

    elif choice == "2":
        print("\n--- YOUR EXPENSES ---")

        if len(expenses) == 0:
            print("No expenses found.")

        for expense in expenses:
            print("Name:", expense["name"])
            print("Amount: ₹", expense["amount"])
            print("Category:", expense["category"])
            print("--------------------")

    elif choice == "3":
        total = sum(item["amount"] for item in expenses)
        print("Total expenses: ₹", total)

    elif choice == "4":
        print("Thank you for using Student Expense Tracker!")
        break

    else:
        print("Invalid choice!")