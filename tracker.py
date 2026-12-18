
# Expense Tracker
# Author: Matthew Jerard P. Garcia
# Project: Expense Tracker | Installment 6

def print_banner():
    """Print the expense tracker banner."""
    print("=" * 40)
    print("           EXPENSE TRACKER")
    print("      Know where your money goes.")
    print("=" * 40)


def print_menu():
    """Display the main menu."""
    print()
    print("MAIN MENU")
    print("  [1] Add an expense")
    print("  [2] View all expenses")
    print("  [3] Show total spent")
    print("  [4] Exit")


def print_footer(name):
    """Print the closing footer."""
    print("-" * 40)
    print(f"Made by: {name} | Installment 6")
    print("=" * 40)


def calculate_tax(subtotal, tax_percent):
    """Calculate and return the tax."""
    return subtotal * (tax_percent / 100)


def size_message(amount):
    """Return the expense size message."""
    if amount > 200:
        return "Huge expense - are you sure?"
    elif amount > 100:
        return "Big expense."
    elif amount > 50:
        return "Moderate expense."
    else:
        return "Small expense."


def add_expense(expenses):
    """Ask for expense details and add a record."""
    item = input("Item? ")
    amount = float(input("Amount? "))
    category = input("Category? ").lower()

    expense = {
        "item": item,
        "amount": amount,
        "category": category
    }

    expenses.append(expense)
    print(size_message(amount))


def show_expenses(expenses):
    """Display all saved expenses."""
    print()

    if len(expenses) == 0:
        print("No expenses yet.")
    else:
        for number, expense in enumerate(expenses, 1):
            print(
                f"{number}. {expense['item']} "
                f"({expense['category']}):\t"
                f"${expense['amount']:.2f}"
            )


def show_total(expenses, tax_percent, budget):
    """Calculate and display the expense summary."""
    subtotal = 0
    count = 0

    for expense in expenses:
        subtotal += expense["amount"]
        count += 1

    tax = calculate_tax(subtotal, tax_percent)
    total = subtotal + tax
    left = budget - total

    print()
    print("EXPENSE SUMMARY")
    print(f"Expenses:\t{count}")
    print(f"Subtotal:\t${subtotal:.2f}")
    print(f"Tax ({tax_percent:.1f}%):\t${tax:.2f}")
    print(f"Grand total:\t${total:.2f}")

    if total > budget:
        print(f"Over budget by ${total - budget:.2f}!")
    elif total > budget * 0.90:
        print(f"Careful: only ${left:.2f} left.")
    else:
        print(f"Within budget. ${left:.2f} left.")


def main():
    """Run the expense tracker program."""
    expenses = []

    print_banner()

    name = input("What's your name? ")
    tax_percent = float(input("Tax rate %? "))
    budget = float(input("Your budget? "))

    print(f"Welcome, {name}!")

    choice = ""

    while choice != "4":
        print_menu()
        choice = input("Choose 1-4: ")

        if choice == "1":
            add_expense(expenses)
        elif choice == "2":
            show_expenses(expenses)
        elif choice == "3":
            show_total(expenses, tax_percent, budget)
        elif choice == "4":
            print(f"Goodbye, {name}!")
            print_footer(name)
        else:
            print("Please choose 1, 2, 3 or 4.")


main()
