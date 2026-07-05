import csv
import os
categories = ["Food", "Transport", "Entertainment", "Shopping", "Other"]

# FUNCTION 1 — Load expenses from CSV
def load_expenses():
    expenses = []
    if os.path.exists("expenses.csv"):
        with open("expenses.csv", "r") as file:
            reader = csv.DictReader(file)
            for row in reader:
                expenses.append({"item": row["item"], "amount": float(
                    row["amount"]), "category": row["category"]})
        print(f"file loaded{len(expenses)} previous expenses. \n")
    return expenses


# FUNCTION 2 — Save expenses to CSV
def save_expenses(expenses):
    with open("expenses.csv", "w", newline="") as file:
        writer = csv.DictWriter(
            file, fieldnames=["item", "amount", "category"])
        writer.writeheader()
        writer.writerows(expenses)

    print("\n Expenses saved to expenses.csv!")


# FUNCTION 3 — Add expenses (main loop)
def add_expense(expenses):
    print("Welcome to your Expense Tracker!")
    print("Type 'quit' when you are done.\n")

    while True:
        item_name = input("What did you buy? ")

        if item_name.lower() == "quit":
            break

        item_amount = float(input("How much did it cost? "))

        print("Pick a category:")
        for i, category in enumerate(categories):
            print(f"  {i + 1}. {category}")

        while True:
            choice = input("Enter number (1-5): ")
            if choice.isdigit() and 1 <= int(choice) <= len(categories):
                selected_category = categories[int(choice) - 1]
                break
            print("❌ Invalid choice. Please enter a number between 1 and 5.")

        expense = {"item": item_name, "amount": item_amount,
                   "category": selected_category}
        expenses.append(expense)
        print(f" '{item_name}' added under {selected_category}!\n")


# FUNCTION 4 — Show summary and breakdown
def show_summary(expenses):
    print("\n--- Your Expenses So Far ---")
    for expense in expenses:
        print(
            f"  {expense['item']} — ${expense['amount']} ({expense['category']})")

    total = sum(expense["amount"] for expense in expenses)
    print(f"\n💰 Total spent: ${total:.2f}")

    print("\n--- Spending by Category ---")
    category_totals = {}
    for expense in expenses:
        category = expense["category"]
        category_totals[category] = category_totals.get(
            category, 0) + expense["amount"]
    for category, total in category_totals.items():
        print(f"  {category:<15} → ${total:.2f}")


# MAIN PROGRAM — Where everything runs
expenses = load_expenses()
add_expense(expenses)
show_summary(expenses)
save_expenses(expenses)
