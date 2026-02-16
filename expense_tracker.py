# ==============================
# Expense Tracker Project
# ==============================


# 1️⃣ Add Expense Function
import matplotlib.pyplot as plt
def add_expense():
    try:
        amount = float(input("Enter amount: "))
    except ValueError:
        print("Invalid amount. Please enter a number.")
        return

    category = input("Enter category: ")
    date = input("Enter date (YYYY-MM-DD): ")

    with open("expenses.txt", "a") as file:
        file.write(f"{amount},{category},{date}\n")

    print("Expense added successfully!")


# 2️⃣ View All Expenses
def view_expenses():
    try:
        with open("expenses.txt", "r") as file:
            lines = file.readlines()

            if not lines:
                print("No expenses recorded.")
                return

            print("\n--- All Expenses ---")
            for i, line in enumerate(lines):
                amount, category, date = line.strip().split(",")
                print(f"{i+1}. Amount: ₹{amount} | Category: {category} | Date: {date}")

    except FileNotFoundError:
        print("No expenses found.")


# 3️⃣ View Total Spending
def view_total():
    total = 0

    try:
        with open("expenses.txt", "r") as file:
            for line in file:
                amount, category, date = line.strip().split(",")
                total += float(amount)

        print(f"\nTotal Spending: ₹{total}")

    except FileNotFoundError:
        print("No expenses found.")


# 4️⃣ Category-wise Summary
def category_summary():
    summary = {}

    try:
        with open("expenses.txt", "r") as file:
            for line in file:
                amount, category, date = line.strip().split(",")
                amount = float(amount)

                if category in summary:
                    summary[category] += amount
                else:
                    summary[category] = amount

        if not summary:
            print("No expenses recorded.")
            return

        print("\n--- Category Summary ---")
        for category, total in summary.items():
            print(f"{category}: ₹{total}")

    except FileNotFoundError:
        print("No expenses found.")


# 5️⃣ Delete Expense
def delete_expense():
    try:
        with open("expenses.txt", "r") as file:
            lines = file.readlines()

        if not lines:
            print("No expenses to delete.")
            return

        print("\n--- Expenses ---")
        for i, line in enumerate(lines):
            print(f"{i+1}. {line.strip()}")

        choice = int(input("Enter expense number to delete: "))

        if 1 <= choice <= len(lines):
            lines.pop(choice - 1)

            with open("expenses.txt", "w") as file:
                file.writelines(lines)

            print("Expense deleted successfully!")
        else:
            print("Invalid number.")

    except FileNotFoundError:
        print("No expenses found.")
    except ValueError:
        print("Please enter a valid number.")
def show_graph():
    summary = {}

    try:
        with open("expenses.txt", "r") as file:
            for line in file:
                amount, category, date = line.strip().split(",")
                amount = float(amount)

                if category in summary:
                    summary[category] += amount
                else:
                    summary[category] = amount

        if not summary:
            print("No expenses to display.")
            return

        categories = list(summary.keys())
        amounts = list(summary.values())

        plt.figure()
        plt.bar(categories, amounts)
        plt.xlabel("Category")
        plt.ylabel("Total Amount")
        plt.title("Expense Distribution by Category")
        plt.show()

    except FileNotFoundError:
        print("No expenses found.")

# ==============================
# 6️⃣ Main Program Loop
# ==============================

while True:
    print("\n==== Expense Tracker ====")
    print("1. Add Expense")
    print("2. View Expenses")
    print("3. View Total")
    print("4. Category Summary")
    print("5. Delete Expense")
    print("6. Show Graph")
    print("7. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        add_expense()
    elif choice == "2":
        view_expenses()
    elif choice == "3":
        view_total()
    elif choice == "4":
        category_summary()
    elif choice == "5":
        delete_expense()
    elif choice == "6":
        show_graph()
    elif choice == "7":
        print("Thank you!")
        break
    else:
        print("Invalid choice. Try again.")
