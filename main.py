from model import Expense
from datetime import date


expenses = [

    Expense(
        id=1,
        title="Lunch",
        category="Food",
        amount=150,
        date="2026-12-09"
    ),

    Expense(
        id=2,
        title="Dinner",
        category="Food",
        amount=200,
        date="2026-12-09"
    ),

    Expense(
        id=3,
        title="Bus",
        category="Travel",
        amount=50,
        date="2026-12-09"
    ),

    Expense(
        id=4,
        title="Shopping",
        category="Shopping",
        amount=500,
        date="2026-12-09"
    ),

    Expense(
        id=5,
        title="Taxi",
        category="Travel",
        amount=100,
        date="2026-12-09"
    )
]

def cal_summary(expense : list) -> dict[str,float]:
    
    dict1 = {}
    
    for i in expense:
        cat = i.category
        
        if cat not in dict1:
            dict1[cat] = 0.0
    
        dict1[cat] += i.amount
    return dict1


res =cal_summary(expenses)

print("========== CATEGORY SUMMARY ==========")

for category, amount in res.items():
    print(f"{category:<12}: ₹{amount:.2f}")

total = sum(res.values())

print("--------------------------------------")
print(f"Total        : ₹{total:.2f}")



 