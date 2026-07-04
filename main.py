import csv

# Empty list for all expenses

expenses = []

print("Welcome to your Expense Tracker!")
print("Type 'quit' when you are done.\n")

while True:
    item_name = input("What did you buy? ")

    if item_name.lower() == "quit":
        break

    item_amount = float(input("How much did it cost? "))
    expense = {"item": item_name, "amount": item_amount}
    expenses.append(expense)

    print(f"✅ '{item_name}' added!\n")

print("\n--- Your Expenses So Far ---")
for expense in expenses:
    print(f"  {expense['item']} — ${expense['amount']}")

total = sum(expense["amount"] for expense in expenses)
print(f"\n💰 Total spent: ${total:.2f}")

with open("expenses.csv", "w", newline="") as file:
    writer = csv.DictWriter(file, fieldnames=["item", "amount"])
    writer.writeheader()
    writer.writerows(expenses)

print("expenses save to expenses.csv")