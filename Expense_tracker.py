import csv
import os
from datetime import datetime
import matplotlib.pyplot as plt


# CSV file name
FILE_NAME = "expenses.csv"

# Categories
CATEGORIES = ["Food", "Travel", "Bills", "Shopping", "Other"]

# Ensure file exists with headers
if not os.path.exists(FILE_NAME):
    with open(FILE_NAME, mode='w', newline='') as file:
        writer = csv.writer(file)
        writer.writerow(["Date", "Category", "Amount", "Description"])

def add_expense():
    print("\n--- Add Expense ---")
    print("Categories:", ", ".join(CATEGORIES))
    category = input("Enter category: ").capitalize()
    if category not in CATEGORIES:
        print("Invalid category! Added under 'Other'.")
        category = "Other"

    try:
        amount = float(input("Enter amount: ₹"))
    except ValueError:
        print("Invalid amount! Expense not saved.")
        return

    description = input("Enter description: ")
    date = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    with open(FILE_NAME, mode='a', newline='') as file:
        writer = csv.writer(file)
        writer.writerow([date, category, amount, description])

    print("✅ Expense added successfully!")

def view_summary():
    print("\n--- Expense Summary ---")
    category_totals = {cat: 0 for cat in CATEGORIES}

    with open(FILE_NAME, mode='r') as file:
        reader = csv.DictReader(file)
        for row in reader:
            category_totals[row["Category"]] += float(row["Amount"])

    for category, total in category_totals.items():
        print(f"{category}: ₹{total:.2f}")

    # Plot bar chart
    plt.bar(category_totals.keys(), category_totals.values(), color='skyblue')
    plt.title("Expenses by Category")
    plt.xlabel("Category")
    plt.ylabel("Amount (₹)")
    plt.show()

def main():
    while True:
        print("\n==== Expense Tracker ====")
        print("1. Add Expense")
        print("2. View Summary & Chart")
        print("3. Exit")
        choice = input("Choose an option: ")

        if choice == "1":
            add_expense()
        elif choice == "2":
            view_summary()
        elif choice == "3":
            print("Goodbye! 💰")
            break
        else:
            print("Invalid choice! Try again.")

if __name__ == "__main__":
    main()



