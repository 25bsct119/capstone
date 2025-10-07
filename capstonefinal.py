import csv
import os
from datetime import datetime
import matplotlib.pyplot as plt

# File to store expenses
FILENAME = "expenses.csv"

# Ensure file exists
if not os.path.exists(FILENAME):
    with open(FILENAME, mode='w', newline='') as file:
        writer = csv.writer(file)
        writer.writerow(["Date", "Category", "Amount", "Description"])

# Function to add an expense
def add_expense():
    date = input("Enter date (YYYY-MM-DD) or leave blank for today: ")
    if date == "":
        date = datetime.today().strftime("%Y-%m-%d")
    category = input("Enter category (Food, Travel, Bills, Entertainment, Other): ")
    amount = input("Enter amount: ")
    description = input("Enter description (optional): ")
    
    with open(FILENAME, mode='a', newline='') as file:
        writer = csv.writer(file)
        writer.writerow([date, category, amount, description])
    
    print("Expense added successfully!")

# Function to view all expenses
def view_expenses():
    print("\n--- All Expenses ---")
    with open(FILENAME, mode='r') as file:
        reader = csv.reader(file)
        next(reader)  # Skip header
        for row in reader:
            print(f"Date: {row[0]}, Category: {row[1]}, Amount: ₹{row[2]}, Description: {row[3]}")

# Function to show summary and visualization
def expense_summary():
    categories = {}
    with open(FILENAME, mode='r') as file:
        reader = csv.reader(file)
        next(reader)
        for row in reader:
            cat = row[1]
            amt = float(row[2])
            categories[cat] = categories.get(cat, 0) + amt

    print("\n--- Expense Summary ---")
    for cat, amt in categories.items():
        print(f"{cat}: ₹{amt}")

    # Pie chart
    if categories:
        plt.figure(figsize=(6,6))
        plt.pie(categories.values(), labels=categories.keys(), autopct="%1.1f%%")
        plt.title("Expenses by Category")
        plt.show()
    else:
        print("No expenses to show.")

# Main menu
def main():
    while True:
        print("\nPersonal Expense Tracker")
        print("1. Add Expense")
        print("2. View Expenses")
        print("3. Expense Summary & Chart")
        print("4. Exit")
        choice = input("Enter your choice: ")

        if choice == "1":
            add_expense()
        elif choice == "2":
            view_expenses()
        elif choice == "3":
            expense_summary()
        elif choice == "4":
            print("Exiting... Goodbye!")
            break
        else:
            print("Invalid choice. Try again.")

if __name__ == "__main__":
    main()
