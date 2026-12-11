
from model import Expense
from services import ExpenseManager


manager = ExpenseManager()


# Add expense
expense = Expense(
    id=1,
    title="Lunch",
    category="Food",
    amount=150,
    date="2026-12-11"
)

print("Added:", manager.add_expense(expense))


# View expenses
print("\n========== ALL EXPENSES ==========")

for item in manager.view_expenses():
    print(item)


# Update expense
print("\nUpdated:", manager.update_expense(1, 300))


# Calculate total
print("\nTotal:", manager.calculate_total())


# Delete expense
# print("Deleted:", manager.delete_expense(1))
