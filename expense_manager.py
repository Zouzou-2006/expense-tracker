from datetime import datetime
from data_handler import load_expenses, save_expenses

# 1. Add expense
def add_expense(category, amount, description):
    expenses = load_expenses()
    expense = {
        "date": datetime.now().strftime("%Y-%m-%d"),
        "category": category,
        "amount": float(amount),
        "description": description
    }
    expenses.append(expense)
    save_expenses(expenses)

# 2. Get all expenses
def get_expenses():
    return load_expenses()

# 3. Get summary
def get_summary():
    expenses = load_expenses()
    total = sum(e["amount"] for e in expenses)
    by_category = {}
    for e in expenses:
        by_category[e["category"]] = by_category.get(e["category"], 0) + e["amount"]
    return {"total": total, "by_category": by_category}
