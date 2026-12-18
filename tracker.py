
# Project: Expense Tracker | Installment 3
# Author: Matthew Jerard P. Garcia
# Calculate expenses, tax, and budget.

LINE = "=" * 40
DASH = "-" * 40

print(LINE)
print("           EXPENSE TRACKER")
print("      Know where your money goes.")
print(LINE)

print()
print("MAIN MENU")
print("  [1] Add an expense          (coming soon)")
print("  [2] View all expenses       (coming soon)")
print("  [3] Show total spent        (coming soon)")
print("  [4] Exit                    (coming soon)")

name = input("\nWelcome, what should we call you? ")
print(f"Welcome, {name}! Let's log two expenses.\n")

subtotal = 0

item1 = input("What's your first item? ")
amount1 = float(input("What's the amount? "))
subtotal += amount1

item2 = input("What's your second item? ")
amount2 = float(input("What's the amount? "))
subtotal += amount2

average = subtotal / 2

tax_percent = int(input("Tax rate %? "))
tax = subtotal * (tax_percent / 100)
total = subtotal + tax

budget = float(input("Your budget? "))
over_budget = total > budget
left = budget - total

print()
print(DASH)
print("SUMMARY")
print(f"  - {item1}:\t\t${amount1:.1f}")
print(f"  - {item2}:\t\t${amount2:.1f}")
print(f"Subtotal:\t\t${subtotal:.1f}")
print(f"Average:\t\t${average:.2f}")
print(f"Tax ({tax_percent}%):\t\t${tax:.1f}")
print(f"Grand total:\t\t${total:.1f}")
print(f"Over budget:\t\t{over_budget}")
print(f"Left in budget:\t\t${left:.1f}")
print(DASH)
print(f"Made by: {name} | Installment 3")
