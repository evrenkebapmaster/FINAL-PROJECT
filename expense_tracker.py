# Expense Tracker - Single File
# Author: You
# Description: Simple console-based expense tracker with file storage

# -------------------------------
# Class Definition
# -------------------------------
class Expense:
    def __init__(self, amount, category, description, date):
        self.amount = amount
        self.category = category
        self.description = description
        self.date = date

    # For saving to file (easy to read back)
    def to_string(self):
        return f"{self.amount},{self.category},{self.description},{self.date}"

    # For displaying nicely in console
    def __str__(self):
        return f"{self.description} | ${self.amount} | {self.category} | {self.date}"


# -------------------------------
# Global Variables
# -------------------------------
expenses = []
FILENAME = "expenses.txt"


# -------------------------------
# Functions
# -------------------------------
def load_expenses():
    """Load saved expenses from file at startup."""
    try:
        with open(FILENAME, "r") as file:
            for line in file:
                amount, category, description, date = line.strip().split(",")
                expenses.append(Expense(float(amount), category, description, date))
    except FileNotFoundError:
        pass  # No file yet, start fresh


def save_expenses():
    """Save all expenses to file."""
    with open(FILENAME, "w") as file:
        for expense in expenses:
            file.write(expense.to_string() + "\n")


def add_expense():
    """Add a new expense from user input."""
    amount = float(input("Amount: "))
    category = input("Category: ")
    description = input("Description: ")
    date = input("Date (YYYY-MM-DD): ")

    expense = Expense(amount, category, description, date)
    expenses.append(expense)

    print("Expense added.")


def view_expenses():
    """Print all expenses."""
    if not expenses:
        print("No expenses yet.")
        return

    for expense in expenses:
        print(expense)


def get_total():
    """Calculate and display total spending."""
    total = sum(expense.amount for expense in expenses)
    print(f"Total spent: ${total}")


# -------------------------------
# Main Program
# -------------------------------
# Load previous expenses
load_expenses()

# Menu loop
while True:
    print("\nExpense Tracker")
    print("1. Add expense")
    print("2. View expenses")
    print("3. Show total")
    print("4. Save and exit")

    choice = input("Choose an option: ")

    if choice == "1":
        add_expense()
    elif choice == "2":
        view_expenses()
    elif choice == "3":
        get_total()
    elif choice == "4":
        save_expenses()
        print("Expenses saved. Goodbye.")
        break
    else:
        print("Invalid choice.")
