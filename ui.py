import tkinter as tk
from tkinter import messagebox
from expense_manager import add_expense, get_expenses, get_summary

def run_ui():
    def gui_add_expense():
        category = category_entry.get()
        amount = amount_entry.get()
        description = description_entry.get()

        if not category or not amount:
            messagebox.showerror("Error", "Category and Amount are required.")
            return

        try:
            add_expense(category, amount, description)
            messagebox.showinfo("Success", "Expense added!")
            category_entry.delete(0, tk.END)
            amount_entry.delete(0, tk.END)
            description_entry.delete(0, tk.END)
        except ValueError:
            messagebox.showerror("Error", "Amount must be a number.")

    def gui_show_expenses():
        expense_list.delete(0, tk.END)
        for e in get_expenses():
            expense_list.insert(tk.END, f"{e['date']} | {e['category']} | ${e['amount']} | {e['description']}")

    def gui_show_summary():
        summary = get_summary()
        expense_list.delete(0, tk.END)
        expense_list.insert(tk.END, f"Total Spent: ${summary['total']:.2f}")
        expense_list.insert(tk.END, "---- By Category ----")
        for cat, amt in summary["by_category"].items():
            expense_list.insert(tk.END, f"{cat}: ${amt:.2f}")

    # --- Window Setup ---
    root = tk.Tk()
    root.title("Expense Manager")

    tk.Label(root, text="Category:").grid(row=0, column=0, padx=5, pady=5, sticky="w")
    category_entry = tk.Entry(root, width=30)
    category_entry.grid(row=0, column=1, padx=5, pady=5)

    tk.Label(root, text="Amount:").grid(row=1, column=0, padx=5, pady=5, sticky="w")
    amount_entry = tk.Entry(root, width=30)
    amount_entry.grid(row=1, column=1, padx=5, pady=5)

    tk.Label(root, text="Description:").grid(row=2, column=0, padx=5, pady=5, sticky="w")
    description_entry = tk.Entry(root, width=30)
    description_entry.grid(row=2, column=1, padx=5, pady=5)

    tk.Button(root, text="Add Expense", command=gui_add_expense).grid(row=3, column=0, padx=5, pady=5)
    tk.Button(root, text="Show Expenses", command=gui_show_expenses).grid(row=3, column=1, padx=5, pady=5)
    tk.Button(root, text="Show Summary", command=gui_show_summary).grid(row=3, column=2, padx=5, pady=5)

    expense_list = tk.Listbox(root, width=70, height=12)
    expense_list.grid(row=4, column=0, columnspan=3, padx=5, pady=10)

    root.mainloop()
