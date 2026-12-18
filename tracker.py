
# Project: Expense Tracker | Installment 2
# Author: Matthew Jerard P. Garcia
# Ask the user for two expenses and calculate the total and average.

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

name = input("What's your name? ")
print(f"Welcome, {name}! Let's log two expenses.")

item1 = input("First expense? ")
amount1 = float(input("Amount? "))

item2 = input("Second expense? ")
amount2 = float(input("Amount? "))

total = amount1 + amount2
average = total / 2

print()
print(DASH)
print("SUMMARY")
print(f"  - {item1}:\t\t${amount1:.1f}")
print(f"  - {item2}:\t\t${amount2:.1f}")
print(f"Total spent:\t\t${total:.1f}")
print(f"Average:\t\t${average:.2f}")
print(DASH)
print(f"Made by: {name} | Installment 2")
