import csv
import os
categories = ["Food", "Transport", "Entertainment", "Shopping", "Other"]


expenses = []

if os.path.exists("expenses.csv"):
    with open("expenses.csv", "r") as file:
        reader = csv.DictReader(file)
        for row in reader:
            expenses.append({
                "item": row["item"],
                "amount": float(row["amount"]),
                "category": row["category"]  
            })

    print(f"file loaded{len(expenses)} previous expenses. \n")

print("Welcome to your Expense Tracker!")
print("Type 'quit' when you are done.\n")

while True:
    item_name = input("What did you buy? ")

    if item_name.lower() == "quit":
        break

    item_amount = float(input("How much did it cost? "))
    print("pick a category")
    for i, category in enumerate(categories):
        print(f"  {i + 1}. {category}")
    while True:
        choice = input("enter number 1-5: ")
        if choice.isdigit() and 1<= int(choice) <= len(categories):
            selected_category = categories[int(choice) - 1] 
            break
        print(" invalid choice. pls enter a num between 1 - 5")

    



    expense = {"item": item_name, "amount": item_amount, "category": selected_category}
    expenses.append(expense)

    print(f"✅ '{item_name}' added!\n")

print("\n--- Your Expenses So Far ---")
for expense in expenses:
    print(f"  {expense['item']} — ${expense['amount']} ({expense['category']})")

total = sum(expense["amount"] for expense in expenses)
print(f"\n💰 Total spent: ${total:.2f}")

print("\n spending by category ---")
category_totals = {}

for expense in expenses:
    category = expense["category"]
    category_totals[category] = category_totals.get(category, 0) + expense["amount"]

for category, total in category_totals.items():
    print(f" {category:<15}  {total:.2f}")

with open("expenses.csv", "w", newline="") as file:
    writer = csv.DictWriter(file, fieldnames=["item", "amount", "category"])
    writer.writeheader()
    writer.writerows(expenses)

print("expenses save to expenses.csv")
